from collections import Counter
def expected(line):
    c=Counter()
    ans=[]
    for op in line.split():
        k=op[1:]
        if op.startswith('+'): c[k]+=1
        elif op.startswith('-'):
            assert c[k]>0
            c[k]-=1
            if not c[k]: del c[k]
        else:
            assert op in ('min','max')
            target=(min if op=='min' else max)(c.values(), default=0)
            ans.append(sorted(x for x in c if c[x]==target) or [''])
    return ans
if __name__=='__main__':
    def check(path,bag):
        keys=set(bag)
        ordered=sorted(keys,key=bag.count)
        want=[sorted(x for x in keys if bag.count(x)==bag.count(y)) for y in (ordered[0],ordered[-1])] if keys else [[''],['']]
        assert expected(' '.join(path+['min','max']))==want
        total=1
        if len(path)<7:
            for k in 'ab':
                total+=check(path+['+'+k],bag+k)
                if k in bag: total+=check(path+['-'+k],bag.replace(k,'',1))
        return total
    print(check([],''),'valid prefixes checked')
