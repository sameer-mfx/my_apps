/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { ListRenderer } from "@web/views/list/list_renderer";
import { onMounted, onPatched } from "@odoo/owl";

patch(ListRenderer.prototype, {
    setup() {
        super.setup(...arguments);

        // Some Odoo 19 business widgets use a primary-inherited record-row
        // template. Such templates do not receive extensions registered later
        // on web.ListRenderer.RecordRow, so keep their standard action cells in
        // sync after each render as a universal fallback.
        onMounted(() => this.syncPositionInsertButtons());
        onPatched(() => this.syncPositionInsertButtons());
    },

    /**
     * Return the handle that Odoo selected for the currently rendered list.
     * Compatibility is derived entirely from native renderer metadata; view
     * authors do not need to add a module-specific marker.
     *
     * @returns {string | null}
     */
    getPositionInsertField() {
        return this.props.list.handleField || null;
    },

    getPositionInsertPendingRecords() {
        return (this._samPositionInsertPendingRecords ||= new Set());
    },

    /**
     * Add the same insertion button to Odoo 19 primary-inherited row
     * templates while still relying on their native delete cell as the
     * visibility authority. The standard row template is handled by XML.
     */
    syncPositionInsertButtons() {
        const table = this.tableRef.el;
        if (!table) {
            return;
        }

        const pendingRecords = this.getPositionInsertPendingRecords();
        for (const row of table.querySelectorAll("tr.o_data_row")) {
            const actionCell = row.querySelector("td.o_list_record_remove");
            const deleteButton = actionCell?.querySelector("button[name='delete']");
            const fallbackButton = actionCell?.querySelector(
                ".o_sam_one2many_position_insert[data-sam-position-insert-fallback]"
            );
            const record = this.props.list.records.find(
                (candidate) => String(candidate.id) === row.dataset.id
            );

            if (!deleteButton || !record || !this.canInsertOne2manyLineAfter(record)) {
                fallbackButton?.remove();
                continue;
            }

            const existingButton = actionCell.querySelector(
                ".o_sam_one2many_position_insert"
            );
            if (existingButton) {
                if (existingButton.dataset.samPositionInsertFallback) {
                    existingButton.disabled = pendingRecords.has(record.id);
                }
                continue;
            }

            const button = actionCell.ownerDocument.createElement("button");
            button.type = "button";
            button.className =
                "fa fa-plus o_sam_one2many_position_insert d-print-none";
            button.name = "position_insert";
            button.title = "Insert line below";
            button.setAttribute("aria-label", "Insert line below");
            button.tabIndex = -1;
            button.dataset.samPositionInsertFallback = "1";
            button.disabled = pendingRecords.has(record.id);
            button.addEventListener("click", (ev) => {
                ev.stopPropagation();
                ev.preventDefault();
                const currentRecord = this.props.list.records.find(
                    (candidate) => String(candidate.id) === row.dataset.id
                );
                if (currentRecord) {
                    this.onInsertOne2manyLineAfter(currentRecord, ev);
                }
            });
            deleteButton.before(button);
        }
    },

    /**
     * The insert action deliberately mirrors the standard delete action and
     * adds the extra requirements needed to create and persist a positioned
     * One2many row.
     *
     * @param {import("@web/model/relational_model/record").Record} record
     * @returns {boolean}
     */
    canInsertOne2manyLineAfter(record) {
        const list = this.props.list;
        const sequenceField = this.getPositionInsertField();
        return Boolean(
            sequenceField &&
                this.isX2Many &&
                this.activeActions.type === "one2many" &&
                this.props.editable &&
                !this.props.readonly &&
                this.canCreate &&
                list.handleField === sequenceField &&
                list.fields[sequenceField]?.type === "integer" &&
                typeof list.addNewRecord === "function" &&
                typeof list.resequence === "function" &&
                list.records.includes(record)
        );
    },

    /**
     * Insert a new row after ``record`` using Odoo's normal One2many create
     * and resequence operations. This works with saved and virtual records,
     * including records belonging to an unsaved parent form.
     *
     * @param {import("@web/model/relational_model/record").Record} record
     * @param {PointerEvent} ev
     */
    async onInsertOne2manyLineAfter(record, ev) {
        if (!this.canInsertOne2manyLineAfter(record)) {
            return;
        }

        const button = ev.currentTarget;
        const pendingRecords = this.getPositionInsertPendingRecords();
        if (button.dataset.clicked || pendingRecords.has(record.id)) {
            return;
        }
        pendingRecords.add(record.id);
        button.dataset.clicked = "1";
        button.disabled = true;

        try {
            const list = this.props.list;
            const editedRecord = list.editedRecord;
            if (editedRecord) {
                const pendingChanges = [];
                list.model.bus.trigger("NEED_LOCAL_CHANGES", { proms: pendingChanges });
                await Promise.all([...pendingChanges, editedRecord._updatePromise]);
                const leftEditMode = await list.leaveEditMode({ canAbandon: false });
                if (!leftEditMode) {
                    return;
                }
            }

            const targetRecord = list.records.find((candidate) => candidate.id === record.id);
            if (!targetRecord || !this.canInsertOne2manyLineAfter(targetRecord)) {
                return;
            }

            const newRecord = await list.addNewRecord({
                context: list.context,
                mode: "edit",
                position: "bottom",
            });

            if (list.records.some((candidate) => candidate.id === targetRecord.id)) {
                this.resequencePromise = list.resequence(newRecord.id, targetRecord.id);
                await this.resequencePromise;
            }
        } finally {
            pendingRecords.delete(record.id);
            delete button.dataset.clicked;
            button.disabled = false;
            this.syncPositionInsertButtons();
        }
    },
});
