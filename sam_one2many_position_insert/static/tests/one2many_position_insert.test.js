import { expect, test } from "@odoo/hoot";
import { queryAllTexts } from "@odoo/hoot-dom";

import {
    clickSave,
    contains,
    defineModels,
    fields,
    models,
    mountView,
} from "@web/../tests/web_test_helpers";

import "@sam_one2many_position_insert/js/list_renderer_position_insert";

class PositionParent extends models.Model {
    _name = "sam.position.parent";

    name = fields.Char();
    line_ids = fields.One2many({
        relation: "sam.position.line",
        relation_field: "parent_id",
    });
    tag_ids = fields.Many2many({ relation: "sam.position.line" });

    _records = [
        {
            id: 1,
            name: "Test parent",
            line_ids: [1, 2, 3, 4],
            tag_ids: [1, 2],
        },
    ];
}

class PositionLine extends models.Model {
    _name = "sam.position.line";

    name = fields.Char();
    sequence = fields.Integer({ default: 10 });
    parent_id = fields.Many2one({ relation: "sam.position.parent" });

    _records = [
        { id: 1, name: "Product A", sequence: 10, parent_id: 1 },
        { id: 2, name: "Product B", sequence: 20, parent_id: 1 },
        { id: 3, name: "Product C", sequence: 30, parent_id: 1 },
        { id: 4, name: "Product D", sequence: 40, parent_id: 1 },
    ];
}

defineModels([PositionParent, PositionLine]);

const enabledArch = `
    <form>
        <field name="name"/>
        <field name="line_ids">
            <list editable="bottom" class="o_sam_one2many_position_insert">
                <field name="sequence" widget="handle"/>
                <field name="name"/>
            </list>
        </field>
    </form>
`;

test("inserts a new One2many line immediately below the selected row", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: enabledArch,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(4);
    await contains(".o_data_row:eq(1) .o_sam_one2many_position_insert").click();

    expect(".o_data_row").toHaveCount(5);
    expect(".o_data_row:eq(2)").toHaveClass("o_selected_row");
    expect(queryAllTexts(".o_data_row:not(.o_selected_row) [name='name']")).toEqual([
        "Product A",
        "Product B",
        "Product C",
        "Product D",
    ]);

    await contains(".o_selected_row [name='name'] input").edit("Inserted Product");
    await clickSave();

    expect(queryAllTexts(".o_data_cell[name='name']")).toEqual([
        "Product A",
        "Product B",
        "Inserted Product",
        "Product C",
        "Product D",
    ]);
});

test("supports virtual lines on an unsaved parent record", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        arch: enabledArch,
    });

    await contains(".o_field_x2many_list_row_add a").click();
    await contains(".o_selected_row [name='name'] input").edit("Virtual Product");
    await contains(".o_data_row .o_sam_one2many_position_insert").click();

    expect(".o_data_row").toHaveCount(2);
    expect(".o_data_row:eq(1)").toHaveClass("o_selected_row");
});

test("uses the same per-record invisibility as the delete action", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids">
                    <list editable="bottom" class="o_sam_one2many_position_insert">
                        <field name="sequence" widget="handle"/>
                        <field name="name"/>
                        <control>
                            <delete invisible="name == 'Product B'"/>
                        </control>
                    </list>
                </field>
            </form>
        `,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(3);
    expect(".o_data_row:eq(1) .o_sam_one2many_position_insert").toHaveCount(0);
    expect(".o_data_row:eq(1) button[name='delete']").toHaveCount(0);
});

test("hides the insert action when the One2many is readonly", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids" readonly="1">
                    <list editable="bottom" class="o_sam_one2many_position_insert">
                        <field name="sequence" widget="handle"/>
                        <field name="name"/>
                    </list>
                </field>
            </form>
        `,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(0);
    expect("button[name='delete']").toHaveCount(0);
});

test("follows disabled delete access", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids">
                    <list
                        editable="bottom"
                        delete="0"
                        class="o_sam_one2many_position_insert"
                    >
                        <field name="sequence" widget="handle"/>
                        <field name="name"/>
                    </list>
                </field>
            </form>
        `,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(0);
    expect("button[name='delete']").toHaveCount(0);
});

test("requires create access and an explicit opt-in class", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids">
                    <list editable="bottom" create="0" class="o_sam_one2many_position_insert">
                        <field name="sequence" widget="handle"/>
                        <field name="name"/>
                    </list>
                </field>
            </form>
        `,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(0);
    expect("button[name='delete']").toHaveCount(4);
});

test("does not affect One2many lists without the opt-in class", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids">
                    <list editable="bottom">
                        <field name="sequence" widget="handle"/>
                        <field name="name"/>
                    </list>
                </field>
            </form>
        `,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(0);
    expect("button[name='delete']").toHaveCount(4);
});

test("requires a valid handle field", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids">
                    <list editable="bottom" class="o_sam_one2many_position_insert">
                        <field name="sequence"/>
                        <field name="name"/>
                    </list>
                </field>
            </form>
        `,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(0);
    expect("button[name='delete']").toHaveCount(4);
});

test("does not activate on Many2many fields", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="tag_ids">
                    <list editable="bottom" class="o_sam_one2many_position_insert">
                        <field name="sequence" widget="handle"/>
                        <field name="name"/>
                    </list>
                </field>
            </form>
        `,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(0);
});
