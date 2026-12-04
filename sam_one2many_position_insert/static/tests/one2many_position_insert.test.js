/** @odoo-module **/

import {
    click,
    clickSave,
    editInput,
    getFixture,
    getNodesTextContent,
} from "@web/../tests/helpers/utils";
import { makeView, setupViewRegistries } from "@web/../tests/views/helpers";

import "@sam_one2many_position_insert/js/list_renderer_position_insert";

let serverData;
let target;

const enabledArch = `
    <form>
        <field name="name"/>
        <field name="line_ids">
            <tree editable="bottom" class="o_sam_one2many_position_insert">
                <field name="sequence" widget="handle"/>
                <field name="name"/>
            </tree>
        </field>
    </form>
`;

QUnit.module("One2many Position Insert", (hooks) => {
    hooks.beforeEach(() => {
        target = getFixture();
        setupViewRegistries();
        serverData = {
            models: {
                "sam.position.parent": {
                    fields: {
                        display_name: { string: "Display Name", type: "char" },
                        name: { string: "Name", type: "char" },
                        line_ids: {
                            string: "Lines",
                            type: "one2many",
                            relation: "sam.position.line",
                            relation_field: "parent_id",
                        },
                        tag_ids: {
                            string: "Tags",
                            type: "many2many",
                            relation: "sam.position.line",
                        },
                    },
                    records: [
                        {
                            id: 1,
                            display_name: "Test parent",
                            name: "Test parent",
                            line_ids: [1, 2, 3, 4],
                            tag_ids: [1, 2],
                        },
                    ],
                    onchanges: {},
                },
                "sam.position.line": {
                    fields: {
                        display_name: { string: "Display Name", type: "char" },
                        name: { string: "Name", type: "char" },
                        sequence: {
                            string: "Sequence",
                            type: "integer",
                            default: 10,
                            sortable: true,
                        },
                        parent_id: {
                            string: "Parent",
                            type: "many2one",
                            relation: "sam.position.parent",
                        },
                    },
                    records: [
                        {
                            id: 1,
                            display_name: "Product A",
                            name: "Product A",
                            sequence: 10,
                            parent_id: 1,
                        },
                        {
                            id: 2,
                            display_name: "Product B",
                            name: "Product B",
                            sequence: 20,
                            parent_id: 1,
                        },
                        {
                            id: 3,
                            display_name: "Product C",
                            name: "Product C",
                            sequence: 30,
                            parent_id: 1,
                        },
                        {
                            id: 4,
                            display_name: "Product D",
                            name: "Product D",
                            sequence: 40,
                            parent_id: 1,
                        },
                    ],
                    onchanges: {},
                },
            },
        };
    });

    QUnit.test("inserts below the selected saved One2many row", async (assert) => {
        await makeView({
            type: "form",
            resModel: "sam.position.parent",
            resId: 1,
            serverData,
            arch: enabledArch,
        });

        assert.containsN(target, "button.o_sam_one2many_position_insert", 4);
        await click(target.querySelectorAll("button.o_sam_one2many_position_insert")[1]);

        assert.containsN(target, ".o_data_row", 5);
        assert.hasClass(target.querySelectorAll(".o_data_row")[2], "o_selected_row");
        await editInput(
            target,
            ".o_selected_row .o_field_widget[name=name] input",
            "Inserted Product"
        );
        await clickSave(target);

        assert.deepEqual(
            getNodesTextContent(target.querySelectorAll(".o_data_cell[name=name]")),
            ["Product A", "Product B", "Inserted Product", "Product C", "Product D"]
        );
    });

    QUnit.test("supports virtual lines on an unsaved parent", async (assert) => {
        await makeView({
            type: "form",
            resModel: "sam.position.parent",
            serverData,
            arch: enabledArch,
        });

        await click(target, ".o_field_x2many_list_row_add a");
        await editInput(
            target,
            ".o_selected_row .o_field_widget[name=name] input",
            "Virtual Product"
        );
        await click(
            target.querySelector(".o_data_row button.o_sam_one2many_position_insert")
        );

        assert.containsN(target, ".o_data_row", 2);
        assert.hasClass(target.querySelectorAll(".o_data_row")[1], "o_selected_row");
    });

    QUnit.test("hides when the One2many is readonly", async (assert) => {
        await makeView({
            type: "form",
            resModel: "sam.position.parent",
            resId: 1,
            serverData,
            arch: `
                <form>
                    <field name="line_ids" readonly="1">
                        <tree editable="bottom" class="o_sam_one2many_position_insert">
                            <field name="sequence" widget="handle"/>
                            <field name="name"/>
                        </tree>
                    </field>
                </form>
            `,
        });

        assert.containsNone(target, "button.o_sam_one2many_position_insert");
        assert.containsNone(target, "button[name=delete]");
    });

    QUnit.test("follows disabled delete access", async (assert) => {
        await makeView({
            type: "form",
            resModel: "sam.position.parent",
            resId: 1,
            serverData,
            arch: `
                <form>
                    <field name="line_ids">
                        <tree
                            editable="bottom"
                            delete="0"
                            class="o_sam_one2many_position_insert"
                        >
                            <field name="sequence" widget="handle"/>
                            <field name="name"/>
                        </tree>
                    </field>
                </form>
            `,
        });

        assert.containsNone(target, "button.o_sam_one2many_position_insert");
        assert.containsNone(target, "button[name=delete]");
    });

    QUnit.test("requires create access", async (assert) => {
        await makeView({
            type: "form",
            resModel: "sam.position.parent",
            resId: 1,
            serverData,
            arch: `
                <form>
                    <field name="line_ids">
                        <tree editable="bottom" create="0" class="o_sam_one2many_position_insert">
                            <field name="sequence" widget="handle"/>
                            <field name="name"/>
                        </tree>
                    </field>
                </form>
            `,
        });

        assert.containsNone(target, "button.o_sam_one2many_position_insert");
        assert.containsN(target, "button[name=delete]", 4);
    });

    QUnit.test("does not affect trees without the opt-in class", async (assert) => {
        await makeView({
            type: "form",
            resModel: "sam.position.parent",
            resId: 1,
            serverData,
            arch: `
                <form>
                    <field name="line_ids">
                        <tree editable="bottom">
                            <field name="sequence" widget="handle"/>
                            <field name="name"/>
                        </tree>
                    </field>
                </form>
            `,
        });

        assert.containsNone(target, "button.o_sam_one2many_position_insert");
        assert.containsN(target, "button[name=delete]", 4);
    });

    QUnit.test("requires an integer handle field", async (assert) => {
        await makeView({
            type: "form",
            resModel: "sam.position.parent",
            resId: 1,
            serverData,
            arch: `
                <form>
                    <field name="line_ids">
                        <tree editable="bottom" class="o_sam_one2many_position_insert">
                            <field name="sequence"/>
                            <field name="name"/>
                        </tree>
                    </field>
                </form>
            `,
        });

        assert.containsNone(target, "button.o_sam_one2many_position_insert");
        assert.containsN(target, "button[name=delete]", 4);
    });

    QUnit.test("keeps handle detection isolated per repeated field", async (assert) => {
        await makeView({
            type: "form",
            resModel: "sam.position.parent",
            resId: 1,
            serverData,
            arch: `
                <form>
                    <field name="line_ids">
                        <tree editable="bottom" class="o_sam_one2many_position_insert">
                            <field name="sequence" widget="handle"/>
                            <field name="name"/>
                        </tree>
                    </field>
                    <field name="line_ids">
                        <tree editable="bottom" class="o_sam_one2many_position_insert">
                            <field name="sequence"/>
                            <field name="name"/>
                        </tree>
                    </field>
                </form>
            `,
        });

        const lists = target.querySelectorAll(".o_field_x2many");
        assert.strictEqual(lists.length, 2);
        assert.containsN(lists[0], "button.o_sam_one2many_position_insert", 4);
        assert.containsNone(lists[1], "button.o_sam_one2many_position_insert");
    });

    QUnit.test("does not activate on Many2many fields", async (assert) => {
        await makeView({
            type: "form",
            resModel: "sam.position.parent",
            resId: 1,
            serverData,
            arch: `
                <form>
                    <field name="tag_ids">
                        <tree editable="bottom" class="o_sam_one2many_position_insert">
                            <field name="sequence" widget="handle"/>
                            <field name="name"/>
                        </tree>
                    </field>
                </form>
            `,
        });

        assert.containsNone(target, "button.o_sam_one2many_position_insert");
    });
});
