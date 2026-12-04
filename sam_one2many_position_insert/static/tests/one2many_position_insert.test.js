import { expect, test, waitFor } from "@odoo/hoot";
import { queryAllTexts } from "@odoo/hoot-dom";

import {
    clickSave,
    contains,
    defineModels,
    fields,
    models,
    mountView,
    webModels,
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

    name = fields.Char({ required: true });
    note = fields.Char();
    sequence = fields.Integer({ default: 10 });
    parent_id = fields.Many2one({ relation: "sam.position.parent" });

    _records = [
        { id: 1, name: "Product A", sequence: 10, parent_id: 1 },
        { id: 2, name: "Product B", sequence: 20, parent_id: 1 },
        { id: 3, name: "Product C", sequence: 30, parent_id: 1 },
        { id: 4, name: "Product D", sequence: 40, parent_id: 1 },
    ];
}

PositionLine._onChanges = {
    name(record) {
        record.note = record.name ? `Prepared: ${record.name}` : false;
    },
};

const { ResCompany, ResPartner, ResUsers } = webModels;

defineModels([PositionParent, PositionLine, ResCompany, ResPartner, ResUsers]);

const compatibleArch = `
    <form>
        <field name="name"/>
        <field name="line_ids">
            <list editable="bottom">
                <field name="sequence" widget="handle"/>
                <field name="name"/>
                <field name="note" readonly="1"/>
            </list>
        </field>
    </form>
`;

test("inserts immediately below a selected saved One2many row", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: compatibleArch,
    });

    await contains(".o_data_row:eq(1) .o_sam_one2many_position_insert").click();

    expect(".o_data_row").toHaveCount(5);
    expect(".o_data_row:eq(2)").toHaveClass("o_selected_row");
    expect(queryAllTexts(".o_data_row:not(.o_selected_row) [name='name']")).toEqual([
        "Product A",
        "Product B",
        "Product C",
        "Product D",
    ]);
});

test("saves and preserves the selected row order", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: compatibleArch,
    });

    await contains(".o_data_row:eq(1) .o_sam_one2many_position_insert").click();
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
        arch: compatibleArch,
    });

    await contains(".o_field_x2many_list_row_add a").click();
    await contains(".o_selected_row [name='name'] input").edit("Virtual Product");
    await contains(".o_data_row .o_sam_one2many_position_insert").click();

    expect(".o_data_row").toHaveCount(2);
    expect(".o_data_row:eq(1)").toHaveClass("o_selected_row");
});

test("preserves required-field validation before inserting another line", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: compatibleArch,
    });

    await contains(".o_data_row:eq(1) .o_sam_one2many_position_insert").click();
    await contains(".o_data_row:eq(0) .o_sam_one2many_position_insert").click();

    expect(".o_data_row").toHaveCount(5);
    expect(".o_selected_row .o_field_widget[name='name']").toHaveClass("o_field_invalid");
});

test("preserves standard onchange behavior on the inserted line", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: compatibleArch,
    });

    await contains(".o_data_row:eq(1) .o_sam_one2many_position_insert").click();
    await contains(".o_selected_row [name='name'] input").edit("Onchange Product", {
        confirm: false,
    });

    expect(".o_selected_row .o_field_widget[name='note']").toHaveText(
        "Prepared: Onchange Product"
    );
});

test("prevents duplicate insertion from rapid repeated clicks", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: compatibleArch,
    });

    const button = document
        .querySelectorAll(".o_data_row")[1]
        .querySelector(".o_sam_one2many_position_insert");
    button.click();
    button.click();
    await waitFor(".o_data_row:eq(4)");

    expect(".o_data_row").toHaveCount(5);
});

test("activates automatically without a module-specific XML marker", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: compatibleArch,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(4);
    expect("button[name='delete']").toHaveCount(4);
});

test("uses the same per-record invisibility as the delete action", async () => {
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

test("hides the action when inline editing is disabled", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids">
                    <list>
                        <field name="sequence" widget="handle"/>
                        <field name="name"/>
                    </list>
                </field>
            </form>
        `,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(0);
});

test("hides the action when the One2many field is readonly", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids" readonly="1">
                    <list editable="bottom">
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

test("hides the action when standard delete row actions are disabled", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids">
                    <list editable="bottom" delete="0">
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

test("hides the action when record creation is disabled", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids">
                    <list editable="bottom" create="0">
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

test("rejects One2many lists without a valid handle field", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="line_ids">
                    <list editable="bottom">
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

test("rejects Many2many fields", async () => {
    await mountView({
        type: "form",
        resModel: "sam.position.parent",
        resId: 1,
        arch: `
            <form>
                <field name="tag_ids">
                    <list editable="bottom">
                        <field name="sequence" widget="handle"/>
                        <field name="name"/>
                    </list>
                </field>
            </form>
        `,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(0);
});

test("rejects standalone list views", async () => {
    await mountView({
        type: "list",
        resModel: "sam.position.line",
        arch: `
            <list editable="bottom">
                <field name="sequence" widget="handle"/>
                <field name="name"/>
            </list>
        `,
    });

    expect(".o_sam_one2many_position_insert").toHaveCount(0);
});
