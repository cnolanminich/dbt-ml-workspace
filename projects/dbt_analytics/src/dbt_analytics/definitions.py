import dbt_analytics.defs

from dagster.components import definitions, load_defs


@definitions
def defs():
    return load_defs(defs_root=dbt_analytics.defs)
