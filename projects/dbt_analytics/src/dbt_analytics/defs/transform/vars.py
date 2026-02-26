import dagster as dg
from dagster.components.component.template_vars import template_var


@template_var
def daily_noon_cron(_):
    return dg.AutomationCondition.on_cron("*/5 * * * *").replace(
    old=dg.AutomationCondition.all_deps_updated_since_cron("*/5 * * * *"),
    new=dg.AutomationCondition.all_deps_updated_since_cron("*/10 * * * *"),
    )
