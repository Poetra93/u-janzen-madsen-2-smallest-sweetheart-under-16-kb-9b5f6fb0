import sys,json,re
def g(d,*k):
 for x in k:
  v=d.get(x) if isinstance(d,dict) else None
  if v not in (None,''):return v
 return None
def s(x):return str(x).strip() if x is not None else ''
M={'happy':'that sparkle suits you','sad':"I'm right here beside you",'tired':"let's take it nice and slow",'anxious':'breathe with me, love','worried':'breathe with me, love','excited':'your joy is contagious','angry':"let it out, I'm listening",'lonely':"you're not alone, not now",'stressed':'one small step at a time','bored':"let's find a little spark",'proud':'you earned every bit of that glow','nervous':"we'll get through this together",'calm':'what a lovely calm to share','grateful':'your warmth shines through','scared':'you are safe here with me','sick':"rest now, I'll keep you company",'great':'wonderful, soak it in','down':'I hear you, and I am here','blue':'I hear you, and I am here','okay':'good, steady and warm','fine':'good, steady and warm'}
P=[(r"my (\w+) (?:is|is called|is named) ([^.,;!?]{1,40})",lambda a,b:f"your {a} is {b}"),(r"i have (?:a |an |my )?(\w+) (?:named|called) ([^.,;!?]{1,40})",lambda a,b:f"your {a} is {b}"),(r"my favou?rite (\w+) is ([^.,;!?]{1,40})",lambda a,b:f"your favourite {a} is {b}"),(r"i (like|love|adore|enjoy) ([^.,;!?]{1,40})",lambda a,b:f"you {a} {b}"),(r"i (am|live in|work as) ([^.,;!?]{1,40})",lambda a,b:f"you {a} {b}")]
def F(t):
 f=[]
 for p,fn in P:
  for m in re.finditer(p,t,re.I):
   v=' '.join(fn(*m.groups()).split())
   v=re.split(r" and (?:my |i |he |she |we |they )| but | so | because | when | while ",v,flags=re.I)[0].strip()
   if v and v not in f:f.append(v)
 return f
def T(h):
 u=[];a=[];f=[]
 if isinstance(h,list):
  for t in h:
   if isinstance(t,dict):
    r=s(t.get('role')).lower();x=s(g(t,'content','text','message'))
    if x:(a if r in ('assistant','bot') else u).append(x)
    y=s(g(t,'user'));
    if y:u.append(y)
    y=s(g(t,'assistant','reply','response'))
    if y:a.append(y)
    for z in t.get('facts') or []:
     if s(z):f.append(s(z))
   elif isinstance(t,str) and s(t):u.append(s(t))
 return u,a[-10:],f
O=["I'm so glad you're here","Oh, what a lovely moment to share","You always brighten my day","I'm all ears, truly","What a joy to hear from you","You came to the right place"]
C=["Tell me more, I'm listening.","What's on your heart next?","I'm right here, whenever you need me.","Shall we keep talking a little longer?","You make ordinary moments feel warm.","I'm not going anywhere, love."]
def one(l):
 try:d=json.loads(l)
 except:d={}
 if not isinstance(d,dict):d={}
 n=s(g(d,'name','user_name','username','user','person','first_name')) or 'sweetheart'
 m=s(g(d,'mood','feeling','emotion'));q=s(g(d,'message','text','new_message','input','user_message'))
 u,a,hf=T(g(d,'history','turns','earlier_turns','conversation','previous_turns','messages') or [])
 k=[]
 for t in u:
  for f in F(t[:500]):
   if f not in k:k.append(f)
 for f in hf:
  if f not in k:k.append(f)
 k=k[:20]
 new=[f for f in F(q[:500]) if f not in k]
 r=''
 if k:
  w=set(re.findall('[a-z]+',q.lower()));c=[f for f in k if set(re.findall('[a-z]+',f))&w]
  p=c or k;r=p[sum(q.encode())%len(p)]
 i=(sum(q.encode())+len(u))%len(O);j=(sum(q.encode())*3+len(u))%len(C)
 for _ in range(6):
  p=[f"{n}, {O[i]}."]
  if m:
   v=next((v for kk,v in M.items() if kk in m.lower()),'')
   p.append(f"I hear you're feeling {m}, {v}." if v else f"I hear you're feeling {m}.")
  if r:p.append(f"And yes, I still remember {r}." if '?' in q else f"I still remember {r}.")
  p.append(C[j]);t=' '.join(p)
  if t not in a:break
  i=(i+1)%len(O);j=(j+1)%len(C)
 return {'reply':t,'facts':new}
def main():
 L=[x for x in sys.stdin.read().splitlines() if x.strip()] or ['']
 for x in L:
  try:print(json.dumps(one(x),ensure_ascii=False))
  except Exception:print(json.dumps({'reply':"Hello, sweetheart, I'm so glad you're here, tell me anything, I'm listening.",'facts':[]}))
main()
