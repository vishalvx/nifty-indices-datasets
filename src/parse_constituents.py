import os
import json
import re

def parse_txt_file(file_path):
    with open(file_path, "r") as fh:
        content = fh.read()
    
    blocks = re.split(r"(?=EFFECTIVE_DATE:)", content)
    
    results = []
    for block in blocks:
        if not block.strip():
            continue
        date_match = re.search(r"EFFECTIVE_DATE:\s*(\d{4}-\d{2}-\d{2})", block)
        if not date_match:
            continue
        effective_date = date_match.group(1)
        
        indices = ["NIFTY_MIDCAP_50", "NIFTY_SMALLCAP_50", "NIFTY500_MOMENTUM_50"]
        block_result = {"effective_date": effective_date}
        
        for idx in indices:
            idx_section = re.search(rf"INDEX:\s*{idx}\s*([\s\S]*?)(?=INDEX:|EFFECTIVE_DATE:|$)", block)
            if idx_section:
                sec_text = idx_section.group(1)
                inc_match = re.search(r"INCLUSIONS:\s*([^\n]*)", sec_text)
                exc_match = re.search(r"EXCLUSIONS:\s*([^\n]*)", sec_text)
                
                inclusions = [s.strip() for s in inc_match.group(1).split(",") if s.strip()] if inc_match else []
                exclusions = [s.strip() for s in exc_match.group(1).split(",") if s.strip()] if exc_match else []
                
                block_result[idx] = {
                    "inclusions": inclusions,
                    "exclusions": exclusions
                }
        results.append(block_result)
    return results

def main():
    resources_dir = "raw-resources"
    parsed_dir = "raw-resources/parsed"
    os.makedirs(parsed_dir, exist_ok=True)
    
    for fn in os.listdir(parsed_dir):
        if fn.endswith(".json"):
            os.remove(os.path.join(parsed_dir, fn))
            
    for filename in os.listdir(resources_dir):
        if filename.endswith(".txt"):
            filepath = os.path.join(resources_dir, filename)
            parsed_blocks = parse_txt_file(filepath)
            for idx, parsed_data in enumerate(parsed_blocks):
                out_name = filename.replace(".txt", f"_{idx}.json")
                with open(os.path.join(parsed_dir, out_name), "w") as fh:
                    json.dump(parsed_data, fh, indent=2)
                print(f"Parsed block {idx} from {filename} -> {out_name}")

if __name__ == "__main__":
    main()
