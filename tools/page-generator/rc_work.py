"""Hindi + Bengali work-pay pages: all moved to their own modules (p_salary_*, p_tds_*, p_hra_*, p_epf_*, p_gratuity_*). PAGES is empty."""
from regional import glance, note, table
from rmake import make
from rtext import h, p, ul, ol

PAGES = []

# ---------------------------------------------------------------- salary
# Moved to p_salary_hi.py and p_salary_bn.py (CTC table from calc-core.js via tax3_data.py): python3 build.py p_salary_hi p_salary_bn

# ---------------------------------------------------------------- HRA, EPF, gratuity
# Moved to p_hra_hi/bn.py, p_epf_hi/bn.py and p_gratuity_hi/bn.py (figures from work_calc.py; EPF rate read from the
# English page): python3 build.py p_hra_hi p_hra_bn p_epf_hi p_epf_bn p_gratuity_hi p_gratuity_bn

# ---------------------------------------------------------------- TDS
# Moved to p_tds_hi.py and p_tds_bn.py (sections and worked table, thresholds as on the English page): python3 build.py p_tds_hi p_tds_bn
