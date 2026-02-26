import dagster as dg
from dagster.components.component.template_vars import template_var


@template_var
def daily_noon_cron(_):
    return dg.AutomationCondition.on_cron("* * * * *")
