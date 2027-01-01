# Auf dem PC: blender -b -P pc.py -- <szene> <Breite> <Höhe> <Proben> [ebenen]
import os,sys
R=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); a=sys.argv[sys.argv.index('--')+1:]
os.environ.update(RT_MODELLE=R,RT_GPU='OPTIX' if 'optix' in a else 'CUDA',FEIN='1'); sys.path.insert(0,os.path.dirname(R)+'/pakete')
if 'ebenen' in a: a.remove('ebenen'); os.environ['EBENEN']='1'
if 'feuer' in a: a.remove('feuer'); os.environ.update(EBENEN='1',FEUER='1')
if 'optix' in a: a.remove('optix')
os.chdir(R+'/welt'); sys.argv=['szene.py',*a]; sys.path.insert(0,R+'/welt'); d='szene.py'
if 'karte' in a: a.remove('karte'); d='karte.py'; sys.argv=[d,*a]
exec(compile(open(d,encoding='utf-8').read(),d,'exec'),{'__name__':'__main__'})
