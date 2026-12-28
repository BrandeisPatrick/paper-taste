"""COUNTS from public data: pairs of 3D objects with the question "Which 3D model looks better?", for each kind.   python public_votes.py FOLDER
FOLDER holds the parquet files of huggingface.co/datasets/Rapidata/text-to-3d-with-llm-code (CC BY 4.0), or copies with only the five columns used here.
Strict part: both objects come from models with an MIT or Apache licence (the list M). TESTING ONLY, see plan/DESIGN.md."""
import glob, sys
import pandas as pd
USED = ['model1', 'model2', 'prompt', 'prompt_tags', 'weighted_results_video1_preference']
M = {'deepseek-v4-pro', 'deepseek-v4.1-flash-1017-thinking', 'glm-5.3-flash', 'qwen3.8-27b', 'qwen4-35b-a3b', 'inkling-2-mini'}
files = sorted(glob.glob(sys.argv[1].rstrip('/') + '/**/*.parquet', recursive=True))
d = pd.concat([pd.read_parquet(f, columns=USED) for f in files], ignore_index=True)
p = d[d.model1.isin(M) & d.model2.isin(M) & d.weighted_results_video1_preference.notna()]
n = {k: int(p.prompt_tags.map(lambda t: k in list(t)).sum()) for k in ('Animals & creatures', 'Buildings & architecture', 'Furniture & household objects', 'Instruments & tools', 'Vehicles')}
print('files', len(files), 'rows', len(d), 'strict pairs with this question', len(p), 'different prompts', p.prompt.nunique())
print(n)
print('three kinds of the plan (props = furniture + tools)', sum(v for k, v in n.items() if k[0] != 'A'))
