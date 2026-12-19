import csv,json,statistics,ast
from pathlib import Path
folder=Path('Results1')
def read(p):
    with open(p,encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f)
pred={r['line_id']:r for r in read(folder/'Vignesh_MUC03_Pending_Predictions.csv')}
items={r['sku']:r['description'] for r in read(folder/'cleaned_catalogue.csv')}
rows=[]
for r in read(folder/'cleaned_orders.csv'):
    if r['status']=='Pending':
        p=pred[r['line_id']]
        rows.append([r['line_id'],r['raw_description'],p['predicted_sku'],p['route'],r['branch'],r['order_date'],int(r['qty'])])
assert len(rows)==len(pred)==25000 and [r[0] for r in rows]==list(pred)
models=['llama3.2:3b','gemini-3.1-flash-lite']
answers=[]
for name in models:
    f=folder/(name.replace(':','_')+'.jsonl')
    answers.append({r['line_id']:r for r in map(json.loads,f.read_text(encoding='utf8').splitlines())})
gold=[r for r in read('MUC03_Attribute_Gold_Set.csv') if all(r['line_id'] in d for d in answers)]
fields=[]
for field in ['product_type','material','size','length','grade','finish']:
    truth=[r['gold_'+field].lower().strip() for r in gold]
    absent=truth.count('not stated')
    scores=[];inv=[]
    for d in answers:
        guesses=[d[r['line_id']][field].lower().strip() for r in gold]
        scores.append(sum(x==y for x,y in zip(truth,guesses))/len(gold))
        bad=sum(x=='not stated' and y not in ['not stated','invalid'] for x,y in zip(truth,guesses))
        inv.append(f'{bad} ({bad/absent:.1%})' if absent else '—')
    fields.append([field.replace('_',' ').capitalize(),*scores,absent,*inv])
timing=[]
for i,d in enumerate(answers):
    times=[d[r['line_id']]['seconds'] for r in gold]
    timing.append([models[i],statistics.mean(f[i+1] for f in fields),statistics.median(times),statistics.mean(times)])
data=dict(rows=rows,items={r[2]:items[r[2]] for r in rows},auto=sum(r[3]=='auto' for r in rows),gold=dict(fields=fields,timing=timing,n=len(gold)))
notebook=Path('Vignesh_MUC03.ipynb')
if not notebook.exists():
    notebook=Path('Vignesh_MUC03_Manual.ipynb')
cells=json.loads(notebook.read_text(encoding='utf8'))['cells']
prompt=next(''.join(c['source']) for c in cells if ''.join(c['source']).startswith('prompt ='))
data['prompt']=ast.literal_eval(ast.parse(prompt).body[0].value)
data['keys']=['product_type','material','size','length','grade','finish']
data['examples']=[]
for r in gold:
    line=r['line_id']
    expected=[r['gold_'+k] for k in data['keys']]
    outputs=[[d[line][k] for k in data['keys']] for d in answers]
    data['examples'].append([line,r['raw_description'],expected,*outputs])
print(len(gold),len(rows),data['auto'])
# Keep the dashboard layout and replace only its embedded data.
page=Path('index.html')
before, rest=page.read_text(encoding='utf8').split('const data=',1)
after=rest.split(';\nconst $=',1)[1]
payload=json.dumps(data,separators=(',',':')).replace('<',chr(92)+'u003c')
page.write_text(before+'const data='+payload+';\nconst $='+after,encoding='utf8')
