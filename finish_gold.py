import subprocess,sys,time
from pathlib import Path
def run(which):
    return subprocess.Popen([sys.executable,'-u','resume_gold.py',which],stdout=open('Results1/'+which+'_progress.log','w'),stderr=subprocess.STDOUT)
def refresh():
    subprocess.run([sys.executable,'refresh_gold.py'],stdout=open('Results1/gold_summary.log','w'),stderr=subprocess.STDOUT,check=True)
jobs=[run('hosted')]
refresh()
while any(job.poll() is None for job in jobs):
    time.sleep(300)
    refresh()
refresh()
