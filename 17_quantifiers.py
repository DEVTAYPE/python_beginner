import re

# * : Puede aparecer 0 o más veces

# texto = "ac abc abbc abbbc abbbbc"
# pattern_star = r'ab*c'

# print(re.findall(pattern_star, texto))

# +: Puede aparecer 1 o más veces

# texto = "ac abc abbc abbbc ababbbc"
# pattern_plus = r'a+'

# print(re.findall(pattern_plus, texto))


# ?: Puede aparecer 0 o 1 vez

texto = "ac abc abbc abbbc abbbbc"
pattern_question = r'b?c' # b puede aparecer 0 o 1 vez

print(re.findall(pattern_question, texto))
