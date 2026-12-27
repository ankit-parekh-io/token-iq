from context import *
import tiktoken
ENC=tiktoken.get_encoding('cl100k_base')
def tokens(value):
    return len(ENC.encode(json.dumps(value,separators=(',',':'),sort_keys=True)))
def records():
    return [dict(id='Order'+str(410+i),region=['North','East','West'][i%3],
                 quantity=1+i%5,stock=2+i%4,priority=i%2==0,
                 history=['Order received','Stock count updated','Dispatch window requested'])
            for i in range(12)]
def choose(rows,key):
    return next(r for r in rows if r['id']==key)
def inventory(r,last):return {'ready':r['stock']>=r['quantity']}
def dispatch(r,last):
    return {'route':('Express' if r['priority'] else 'Standard') if last['ready'] else 'Hold'}
def writer(r,last):return r['id']+' / '+r['region']+' / '+last['route']
def expected(r):
    route='Hold' if r['quantity']>r['stock'] else ('Standard','Express')[r['priority']]
    return ' / '.join([r['id'],r['region'],route])
def task(rows,key,store=None):
    turns=[]
    previous=None
    started=time.perf_counter()
    for agent in [inventory,dispatch,writer]:
        t=time.perf_counter()
        source=rows if store is None else [store.get(agent.__name__,'orders',key)]
        payload=dict(task=agent.__name__,order=key,context=source,previous=previous)
        previous=agent(choose(source,key),previous)
        turns.append(dict(role=agent.__name__,inputs=tokens(payload),outputs=tokens(previous),
                          ms=round((time.perf_counter()-t)*1000,3)))
    return dict(output=previous,turns=turns,tokens=sum(x['inputs']+x['outputs'] for x in turns),
                ms=round((time.perf_counter()-started)*1000,3))
def run(s):
    orders=records()
    for r in orders:s.put('Index','orders',r['id'],r)
    paired=[]
    for i,r in enumerate(orders):
        pair={'key':r['id'],'expected':expected(r)}
        for mode in (['full','selective'] if i%2==0 else ['selective','full']):
            pair[mode]=task(orders,r['id'],s if mode=='selective' else None)
            pair[mode]['correct']=pair[mode]['output']==pair['expected']
        paired.append(pair)
    assert all(p['full']['correct'] and p['selective']['correct'] for p in paired)
    return dict(pairs=paired,orders=orders,index_tokens=sum(map(tokens,orders)),encoding='cl100k_base')
if __name__=='__main__':execute('TokenIQ',run)
