import sys, nbformat as nbf
src=open(sys.argv[1]).read().split('\n# %%')
cells=[]
for i,c in enumerate(src):
    c=c if i==0 else '# %%'+c
    head,_,body=c.partition('\n')
    if head.startswith('# %% [markdown]'):
        cells.append(nbf.v4.new_markdown_cell('\n'.join(l[2:] if l.startswith('# ') else l.lstrip('#') for l in body.strip('\n').split('\n'))))
    else:
        cells.append(nbf.v4.new_code_cell(body.strip('\n')))
nb=nbf.v4.new_notebook(); nb.cells=cells
nb.metadata['kernelspec']={'name':'python3','display_name':'Python 3','language':'python'}
nbf.write(nb,sys.argv[2]); print(len(cells),'cells')
