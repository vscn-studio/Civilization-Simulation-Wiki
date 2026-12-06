"""Generate configuration meaning and validation rules without source inventories."""
from wiki_content import ROOT
from local_inputs import source_dir
from config_semantics import generate_config_defaults, generate_config_semantics

src = source_dir('SERAPH_SURVIVAL_SOURCE', 'Seraph Living Survival Simulation')/'src'
generate_config_defaults(ROOT, src)
generate_config_semantics(ROOT, src)
print('updated survival configuration defaults and instance checks')
