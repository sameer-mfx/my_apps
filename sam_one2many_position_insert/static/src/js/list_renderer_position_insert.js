/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { ListRenderer } from "@web/views/list/list_renderer";

const POSITION_INSERT_CLASS = "o_sam_one2many_position_insert";

patch(ListRenderer.prototype, {
    /**
     * Return the handle field when the embedded tree opts in with the
     * schema-safe ``o_sam_one2many_position_insert`` XML class.
     *
     * @returns {string | null}
     */
    getPositionInsertField() {
        const xmlDoc = this.props.archInfo.xmlDoc;
        const classNames = xmlDoc?.getAttribute("class")?.trim().split(/\s+/) || [];
        const handleField = xmlDoc
            ?.querySelector('field[widget="handle"]')
            ?.getAttribute("name");
        return classNames.includes(POSITION_INSERT_CLASS) &&
            handleField === this.props.list.handleField
            ? handleField
            : null;
    },

    /**
     * The insert action mirrors Odoo 17's standard x2many remove action and
     * adds the requirements needed to create and persist a positioned row.
     *
     * @param {import("@web/model/relational_model/record").Record} record
     * @returns {boolean}
     */
    canInsertOne2manyLineAfter(record) {
        const list = this.props.list;
        const sequenceField = this.getPositionInsertField();
        const deleteAllowed =
            "unlink" in this.activeActions
                ? this.activeActions.unlink
                : this.activeActions.delete;
        return Boolean(
            sequenceField &&
                this.isX2Many &&
                this.activeActions.type === "one2many" &&
                this.props.editable &&
                !this.props.readonly &&
                this.canCreate &&
                deleteAllowed &&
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
        if (button.dataset.clicked) {
            return;
        }
        button.dataset.clicked = "1";
        button.disabled = true;

        try {
            const list = this.props.list;
            const sequenceField = this.getPositionInsertField();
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

            if (!list.canResequence()) {
                await list.sortBy(sequenceField);
            }

            const targetIndex = list.records.indexOf(record);
            const targetRecord = list.records.find((candidate) => candidate.id === record.id);
            if (!targetRecord) {
                return;
            }

            const newRecord = await list.addNewRecord({
                context: list.context,
                mode: "edit",
                position: "bottom",
            });

            const currentTarget =
                list.records.find((candidate) => candidate.id === targetRecord.id) ||
                list.records[targetIndex];
            const currentNewRecord =
                list.records.find((candidate) => candidate.id === newRecord.id) ||
                list.records.at(-1);

            if (currentTarget && currentNewRecord && currentTarget !== currentNewRecord) {
                await list.resequence(currentNewRecord.id, currentTarget.id);
            }
        } finally {
            delete button.dataset.clicked;
            button.disabled = false;
        }
    },
});
