import os,re
d=os.getenv('MAKEFUN_INPUT_DIR','/input');f=os.listdir(d)[0]
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(d+'/'+f).read()))),file=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w'))