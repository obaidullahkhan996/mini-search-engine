import re
from pathlib import Path

folder = Path(__file__).parent / "data"
files = list(folder.glob("*.txt"))

search_term = input("What do you want to search for? ").lower()
keywords = search_term.split()
results = []

for file in files:
    matched_keywords = []
    
    content = file.read_text(encoding="utf-8")
    lower_content = content.lower()

    matching_lines = []

    for line in content.splitlines():
        if any(keyword in line.lower() for keyword in keywords):
            matching_lines.append(line.strip())

    count = 0

    for keyword in keywords:
        if keyword in lower_content:
            matched_keywords.append(keyword)


       
        count += lower_content.count(keyword)    


    if count > 0:
        results.append((count, file.name, matching_lines, matched_keywords))
        

results.sort(key=lambda item: (len(item[3]), item[0]), reverse=True)






print("\n=== SEARCH RESULTS ===")



if not results:
    print(f"No results found for '{search_term}'")
    print("Try another keyword.")
else:
    
    print("Total matching files:", len(results))

    for count, filename, matching_lines, keyword in results:

        print("Count:", count)
        print("Name:", filename)
        print("Matched keywords:", ", ".join(keyword))
        print("Matching lines:")


        for line in matching_lines:
            highlighted = line

            for word in keyword:
                highlighted = re.sub(
                    word,
                    word.upper(),
                    highlighted,
                    flags=re.IGNORECASE
                )

            print("-", highlighted)

        print("-" * 30)     

       


    
    

    