from pathlib import Path
import csv,statistics
root=Path(__file__).resolve().parent
def read(name):
 with (root/'results'/name).open() as f:return [list(map(float,row)) for row in csv.reader(f)]
rows=[]
def put(tab,key,pub,vals):
 if not isinstance(vals,list): vals=[vals]
 avg=statistics.mean(vals)
 rows.append([tab,area,key,pub,round(avg,9),round(avg-pub,9),round(min(vals),9),round(max(vals),9),len(vals)])
for n in (105,98):
 sec=n==105
 area='SEC' if sec else 'NWC'
 mor=read(f'moran_{n}.csv')
 ref=[(.4964,7.1193),(.5544,7.9350),(.6448,9.2059),(.6001,8.5778)] if sec else [(.4075,8.0131),(.5147,10.0703),(.3840,7.5631),(.5012,9.8098)]
 for (year,i,z,*_), (a,b) in zip(mor,ref):
  put(1,f'I {int(year)}',a,i);put(1,f'z {int(year)}',b,z)
 fixed=read(f'fijos_{n}.csv')
 for typ,obs,exp in zip(['región','tiempo'],fixed,[(327.0395,105,0),(2.2697,3,.5184)] if sec else [(335.1782,98,0),(17.8192,3,.0005)]):
  for key,val,pub in zip(['LR','gl','p'],obs,exp):put(2,key+' '+typ,pub,val)
 R=read(f'modelos_{n}.csv')
 def add(tab,keys,expected,offset):
  assert len(keys)==len(expected)
  for j,(k,e) in enumerate(zip(keys,expected)):put(tab,k,e,[r[offset+j] for r in R])
 add(3,['LR SAR','LR SEM','p SAR','p SEM'],[22.0463,2.668,0,.2634] if sec else [24.6731,8.1582,0,.0169],0)
 add(4,['log-verosimilitud','R2','corr2 (rotulado R2 ajustado)','sigma2'],[403.97,.7077,.648,.0061] if sec else [470.81,.7636,.695,.0035],4)
 names=['QPSI','PIBpc']+(['lambda'] if sec else ['W QPSI','W PIBpc','rho'])
 add(4,names+['t '+k for k in names],[-.319,.001,.333,-19.748,.648,5.217] if sec else [-.344,0,.148,-.003,.355,-20.772,-.078,3.791,-2.295,4.166],8)
 put(4,'N',315 if sec else 294,n*3)
 if sec:
  for eff in ('directo','total'):
   add(5,[eff+' QPSI',eff+' PIBpc'],[-.319,.001],8);add(5,['t '+eff+' QPSI','t '+eff+' PIBpc'],[-19.748,.648],11)
 else:
  terms=[f'{e} {v}' for e in ('directo','indirecto','total') for v in ('QPSI','PIBpc')]
  add(5,terms+['t '+k for k in terms],[-.344,0,.036,-.005,-.308,-.005,-21.158,-.369,.905,-2.300,-7.140,-2.334],18)
 print(area,len(R),sum(r[2]<.05 and (r[3]>=.05)==sec for r in R))
with (root/'results'/'Comparison.csv').open('w',encoding='utf-8-sig',newline='') as f:
 out=csv.writer(f,delimiter=';')
 out.writerow(['Tabla','Grupo','Indicador','Artículo','MATLAB (media si hay réplicas)','Diferencia','Mínimo','Máximo','Ejecuciones'])
 out.writerows([[str(x).replace('.',',') if isinstance(x,float) else x for x in row] for row in sorted(rows,key=lambda x:x[0])])
print(len(rows), "comparisons. Ward sample and matches:",read("ward_summary.csv")[0])
for name in sorted((root/'reference').glob('*_*.csv')):
 fresh=read(name.name)
 with name.open() as f:
  before=[list(map(float,row)) for row in csv.reader(f)]
 if len(fresh)!=len(before) or any(len(x)!=len(y) for x,y in zip(fresh,before)):
  print(name.name,"different dimensions")
  continue
 print(name.name, "max absolute difference from reference:",max(abs(i-j) for x,y in zip(fresh,before) for i,j in zip(x,y)))
