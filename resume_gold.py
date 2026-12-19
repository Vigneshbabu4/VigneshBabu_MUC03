import json, time, sys, requests
from pathlib import Path
import pandas as pd
from dotenv import dotenv_values

output = Path('Results1')
gold = pd.read_csv('MUC03_Attribute_Gold_Set.csv')
book = json.loads(Path('Vignesh_MUC03.ipynb').read_text(encoding='utf8'))
for cell in book['cells']:
    source = ''.join(cell['source'])
    if source.startswith(('fields = ', 'prompt = ', 'def ask_llama(', 'def ask_gemini(', 'def read_answer(', 'def load_answers(', 'def save_answer(', 'def request_line(')):
        exec(source)

model = local if sys.argv[1] == 'local' else hosted
path = output / (model.replace(':','_') + '.jsonl')
done = {row['line_id'] for row in load_answers(path)}
for line in gold.itertuples():
    if line.line_id in done:
        continue
    for attempt in range(8):
        try:
            row = request_line(model, line)
            break
        except requests.RequestException as error:
            status = getattr(error.response,'status_code',None)
            print('Retry status',status,flush=True)
            if status == 429:
                details = error.response.json().get('error',{}).get('details',[])
                ids = [v.get('quotaId','') for d in details for v in d.get('violations',[])]
                if any('day' in x.lower() for x in ids):
                    sys.exit('Daily limit reached')
            elif status not in [None,500,502,503,504]:
                sys.exit('Request stopped')
            if attempt == 7:
                sys.exit('Retry limit reached')
            time.sleep(65 if status==429 else min(120,5*2**attempt))
    save_answer(path,row)
    done.add(line.line_id)
    if model == hosted:
        time.sleep(6)
print(len(done))
