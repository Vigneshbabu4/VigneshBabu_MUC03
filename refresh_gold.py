import io, contextlib, json, time
from pathlib import Path
import nbformat as nb
import numpy as np
import pandas as pd
from dotenv import dotenv_values

p = Path('Vignesh_MUC03.ipynb')
book = nb.read(p,4)
gold = pd.read_csv('MUC03_Attribute_Gold_Set.csv')
def display(df):
    outputs.append(nb.v4.new_output('display_data',data={'text/plain':df.to_string(),'text/html':df.to_html()}))

for cell in book.cells:
    if cell.cell_type != 'code':
        continue
    source = cell.source
    if not source.startswith(('output = Path(', 'fields = ', 'def load_answers(', 'run_full = ', "columns = ['line_id'", 'for answers in [llama', 'def attribute_scores(', 'reports = {}', 'time_columns = ', 'if common:')):
        continue
    outputs = []
    stream = io.StringIO()
    with contextlib.redirect_stdout(stream):
        exec(source.replace('run_full = True','run_full = False'))
    if stream.getvalue():
        outputs.insert(0,nb.v4.new_output('stream',name='stdout',text=stream.getvalue()))
    cell.outputs = outputs
print(speed.to_string(index=False))
assert len(common) > 0
nb.validate(book)
nb.write(book,p)
