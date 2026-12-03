"""User interface translations and supported language identifiers."""

from flask import g

LANGUAGES = {"zh_CN": "简体中文", "en": "English"}

ENGLISH = {
    "语言": "Language", "默认语言": "System default",
    "切换": "Change", "家庭设置": "Family settings", "家庭名称": "Family name",
    "默认语言": "Default", "时区": "Time zone", "保存设置": "Save settings",
    "确认保存家庭名称、语言和时区？": "Save the family name, language and time zone?",
    "宠物与积分": "Pets and points", "设置 HP 上限、积分换算比例及参与联动的交易类型。": "Set the HP limit, point conversion rate and transaction types.",
    "管理宠物规则": "Manage pet rules", "首页": "Home", "待审批": "Approvals",
    "奖励商城": "Rewards", "任务": "Quests", "家庭成员": "Family", "设置": "Settings",
    "通知": "Notifications", "我的账户": "My account", "退出": "Log out",
    "商城": "Shop", "我的记录": "My activity", "外观": "Appearance", "宠物": "Pet",
    "家长登录": "Grown-up login", "用户名或邮箱": "Username or email", "密码": "Password",
    "在此设备上保持登录": "Stay signed in on this device", "登录": "Log in",
    "管理家庭、任务、积分和奖励商城。": "Manage your family, quests, points and rewards.",
    "返回成员选择": "Back to who's here", "返回选择": "Back to selection",
    "请输入你的 PIN": "Enter your PIN", "清除": "Clear", "进入": "Enter",
    "请让家长先为你设置 4 至 6 位 PIN。": "Ask a parent to set a 4 to 6 digit PIN first.",
    "完成任务、赚取积分，用积分兑换奖励。": "Complete quests, earn points and redeem rewards.",
    "请选择你的身份": "Who are you?", "还没有添加孩子，请家长登录后添加。": "No children yet. A parent can add them after signing in.",
    "首次设置": "First-time setup", "创建首位家长账户并设置家庭信息。": "Create the first parent account and set up your family.",
    "你的姓名": "Your name", "家长姓名": "Parent name", "邮箱": "Email",
    "用户名（可选，用于登录）": "Username (optional, for login)", "确认密码": "Confirm password",
    "家庭时区": "Family time zone", "创建账户并继续": "Create account and continue",
    "字母、数字、下划线、点或连字符": "Letters, numbers, underscores, dots or hyphens",
    "家庭设置已保存。": "Family settings saved.", "时区无效。": "Invalid time zone.",
    "请填写家庭名称。": "Enter a family name.", "语言无效。": "Invalid language.",
    "用户名、邮箱或密码错误。": "Incorrect username, email or password.",
    "登录尝试次数过多，请稍后再试。": "Too many login attempts. Please try again later.",
    "奖励积分": "Points", "原因（必填）": "Reason (required)", "自定义金额": "Custom amount",
    "奖励": "Award", "扣除": "Deduct", "还没有添加孩子。": "No children have been added yet.",
    "添加第一个孩子": "Add your first child", "等待审批": "Awaiting approval", "查看待审批": "View approvals",
    "最近积分变动": "Recent point changes", "暂时还没有记录。": "No activity yet.",
    "今天的任务": "Today's quests", "申请完成": "Submit for approval", "最近获得积分": "Recently earned points",
    "查看所有": "View all", "目前没有任务。先休息一下吧！": "No quests right now. Take a break!",
    "还没有获得积分——去赚取一些积分吧！": "No points earned yet. Go earn some!",
    "去兑换奖励": "Redeem rewards", "去用积分换奖励吧！": "Spend your points on rewards!",
    "取消为它存积分": "Stop saving for this", "选定一个目标，为它存积分": "Choose a goal to save for",
    "添加孩子": "Add child", "姓名": "Name", "初始积分": "Starting points", "登录 PIN": "Login PIN",
    "选择头像": "Choose an avatar", "选择颜色": "Choose a color", "头像": "Avatar", "颜色": "Color",
    "保存": "Save", "重置 PIN": "Reset PIN", "更新 PIN": "Update PIN", "家长": "Parents",
    "添加家长": "Add parent", "电子邮箱": "Email", "我的账号": "My account", "账号信息": "Account details",
    "修改密码": "Change password", "当前密码": "Current password", "新密码": "New password",
    "确认新密码": "Confirm new password", "你的通知将发送到哪里": "Where to send notifications",
    "任务管理": "Manage quests", "添加任务": "Add quest", "任务名称": "Quest",
    "积分": "Points", "描述": "Description", "重复": "Repeat", "每天": "Daily", "每周": "Weekly",
    "一次": "Once", "操作": "Actions", "编辑": "Edit", "删除": "Delete", "取消": "Cancel",
    "添加奖励": "Add reward", "奖励名称": "Reward name", "库存": "Stock", "价格": "Price",
    "我的宠物": "My pet", "我的消息": "My messages", "全部标为已读": "Mark all as read",
    "还没有通知。": "No notifications yet.", "选择外观": "Choose appearance", "应用": "Apply",
    "返回首页": "Back to home", "保存更改": "Save changes", "启用": "Enable", "停用": "Disable",
    "待交付奖励": "Rewards to hand over", "待审核任务": "Quests to check", "项待处理": "waiting",
    "（已扣除）": "already deducted", "没有待交付的奖励。": "Nothing to hand over.", "当前没有待审核事项。": "All caught up.",
    "家庭成员": "Who's here?", "不是":"Not", "清除已记住的账号": "Forget this email","操作人：": "by",
    "项上架中": "on sale", "图标": "Icon", "名称": "Name", "积分": "Points", "说明": "Description", "（可选）": "(optional)",
    "库存设置": "How many are available?", "不限量": "Unlimited", "固定库存": "A fixed number", "周期限量": "Some every day/week",
    "总库存": "Total available", "兑换后库存会减少，拒绝兑换时会恢复。": "Counts down as they're bought, and doesn't come back.",
    "每周期数量": "How many", "周期": "Every", "每天": "Daily", "每周": "Weekly", "每月": "Monthly",
    "适用范围": "For", "每个孩子": "Each child", "全家共享": "The whole family to share",
    "库存会按周期自动重置。": "Resets on its own — nothing to top up.", "上架奖励": "Add to shop", "已下架": "hidden",
    "重新上架": "Show in shop", "下架": "Hide from shop", "确定从商城删除「{{ r.title }}」吗？": "Delete '{{ r.title }}' from the shop?",
    "还没有奖励，请在上方添加。": "No rewards yet. Add the first one above.",
    "项启用中": "active",
    "孩子提交完成申请后，由家长审批；批准后才会发放积分。每周期次数大于 1 时，可重复完成该任务。": "Kids tap 'Done!' and you approve it — points land after that. Set <strong>Times each</strong> above 1 for something worth doing more than once, like a tidy-up round.",

}


def translate(message):
    if getattr(g, "locale", "zh_CN") == "en":
        return ENGLISH.get(message, message)
    return message
