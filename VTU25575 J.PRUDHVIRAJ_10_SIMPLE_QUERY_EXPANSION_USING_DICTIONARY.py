# Simple Query Expansion using dictionary

query = input("Enter query: ")

# predefined synonyms
expansion_dict = {
    "car": ["automobile", "vehicle"],
    "bike": ["bicycle", "cycle"],
    "phone": ["mobile", "smartphone"]
}

expanded_query = [query]

if query in expansion_dict:
    expanded_query.extend(expansion_dict[query])

print("Expanded Query:", " ".join(expanded_query))