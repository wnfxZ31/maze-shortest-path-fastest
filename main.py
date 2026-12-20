import os,sys
T=bytes.maketrans(b'.',b'\0')
def solve(lines):
 # Bidirectional BFS, one level at a time, expanding the smaller
 # frontier. Grid is padded with a wall border; '.' becomes 0
 # (unvisited), the two searches mark cells 1 and 2, walls stay '#'.
 r=len(lines);c=len(lines[0]);w=c+2
 g=bytearray(b'#'*(w*(r+2)))
 for i,row in enumerate(lines):
  g[(i+1)*w+1:(i+1)*w+1+c]=row.translate(T)
 s=g.index(83);e=g.index(69);g[s]=1;g[e]=2
 fa=[s];fb=[e];da=db=0
 while fa and fb:
  if len(fa)<=len(fb):
   da+=1;nxt=[];ap=nxt.append
   for x in fa:
    y=x-1;v=g[y]
    if v==2:return da+db
    if not v:g[y]=1;ap(y)
    y=x+1;v=g[y]
    if v==2:return da+db
    if not v:g[y]=1;ap(y)
    y=x-w;v=g[y]
    if v==2:return da+db
    if not v:g[y]=1;ap(y)
    y=x+w;v=g[y]
    if v==2:return da+db
    if not v:g[y]=1;ap(y)
   fa=nxt
  else:
   db+=1;nxt=[];ap=nxt.append
   for x in fb:
    y=x-1;v=g[y]
    if v==1:return da+db
    if not v:g[y]=2;ap(y)
    y=x+1;v=g[y]
    if v==1:return da+db
    if not v:g[y]=2;ap(y)
    y=x-w;v=g[y]
    if v==1:return da+db
    if not v:g[y]=2;ap(y)
    y=x+w;v=g[y]
    if v==1:return da+db
    if not v:g[y]=2;ap(y)
   fb=nxt
 return -1
def main():
 try:d=os.environ.get('MAKEFUN_INPUT_DIR','/input');name=os.listdir(d)[0];data=open(d+'/'+name,'rb').read()
 except Exception:data=sys.stdin.buffer.read();name=None
 out=[]
 for maze in data.rstrip(b'\n').split(b'\n\n'):
  if maze:out.append(str(solve(maze.split(b'\n'))))
 r=('\n'.join(out)+'\n').encode()
 if name:open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+name.rsplit('.',1)[0]+'.out','wb').write(r)
 else:sys.stdout.buffer.write(r)
main()
