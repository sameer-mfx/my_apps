/** @odoo-module **/

import { Activity } from "@mail/core/web/activity";
import { patch } from "@web/core/utils/patch";

patch(Activity.prototype, {
    async onClickSamReply() {
        const thread = this.thread;
        const action = await this.env.services.orm.call(
            "mail.activity",
            "action_open_sam_activity_reply_wizard",
            [[this.props.activity.id]]
        );
        await this.env.services.action.doAction(action, {
            onClose: () => this.props.onActivityChanged(thread),
        });
    },
});
