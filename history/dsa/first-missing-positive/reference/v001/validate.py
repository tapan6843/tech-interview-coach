import itertools, random, json, subprocess, sys
from pathlib import Path
scratch=Path(sys.argv[1])
def expected(arr):
    target=1
    for v in sorted(arr):
        if v==target: target+=1
    return target
cases=[]
def add(arr,tags):
    cases.append(dict(test_id=f'T{len(cases)+1:03}',tags=tags.split(),input=arr,expected=expected(arr),oracle='Sorted scan in validate.py'))
for arr,tags in [([], 'empty'),([1],'single_element'),([0],'single_element zero'),([2],'single_element'),([3,4,-1,1],'standard mixed'),([1,2,0],'standard zero'),([7,8,9,11,12],'out_of_range'),([-3,-1,0],'nonpositive'),([1,1,2,2],'duplicates'),([2,1,4,3],'permutation'),([1,2,3,5,5],'duplicates edge_case'),([-2147483648,2147483647,1,3],'min_value max_value'),([2,3,4,5,6],'missing_one'),([1,2,3,0],'off_by_one'),([2,2,1,4],'duplicates adversarial')]:
    add(arr,tags)
rng=random.Random(2026)
for n in range(5,105):
    arr=list(range(1,n+1))
    for _ in range(rng.randrange(1,n+1)): arr[rng.randrange(n)]=rng.randint(-n,2*n)
    rng.shuffle(arr)
    add(arr,'randomized')
add(list(range(100000,0,-1)),'stress permutation')
add([1]*100000,'stress duplicates')
small=[a for n in range(6) for a in itertools.product(range(-1,5),repeat=n)]
inputs=small+[c['input'] for c in cases]
def run(cmd,data=''):
    x=subprocess.run(cmd.split(),cwd=scratch,input=data,text=True,capture_output=True,timeout=20)
    x.check_returncode()
    return dict(command=cmd,exit_code=x.returncode,stdout=x.stdout,stderr=x.stderr)
compile_log=run('timeout -k 1 15 javac -J-Xmx128m -proc:none Solution.java TestRunner.java')
log=run('timeout -k 1 5 java -Xmx32m TestRunner',''.join(' '.join(map(str,a))+'\n' for a in inputs))
assert list(map(int,log['stdout'].splitlines()))==list(map(expected,inputs))
r=Path(__file__).parent
(r/'validation.json').write_text(json.dumps(dict(schema_version=1,status='validated',method='Sorted scan versus Java, exhaustive lengths 0 to 5 over -1 through 4 plus suite',exhaustive=len(small),suite=len(cases),compile=compile_log,run=log,limitations='Finite inputs, empty allowed by supplied description.')))
(r.parent.parent/'tests/v001/test-cases.json').write_text(json.dumps(dict(schema_version=1,suite_id='v001',reference_version='v001',problem_version='v001',generator='reference/v001/validate.py, seed 2026',cases=cases)))
print(len(small),len(cases))
