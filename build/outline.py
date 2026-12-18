import sys,re
W=int(sys.argv[2]) if len(sys.argv)>2 else 70
L=open(sys.argv[1]).read().split('\n')
skip_re=re.compile(r'^(Save \d+%|/mo|Select Billing Cycle|Detailed Pricing|No Hidden Charges!|Read More|Monthly|\d (Months|Years?|months) at|1 Years at|[\d.,]+⟦\d+⟧(/mo)?|View Full Features|Add to Cart|\d\.\d / \d+|View Plans|Call \+91.*|\+91 97160 77 160|or start a Sales Chat Now!)$')
i=0;out=[]
shared={'Our Customer Stories':'REVIEWS','Highest Rated Web Hosting Company':'RATINGS',"#2 You're Our Priority 24x7x365":'PRIORITY','Our Global Data Center Locations':'DCMAP'}
while i<len(L):
    l=L[i]
    if l in shared:
        out.append('%d <<%s>>'%(i+1,shared[l]))
        if shared[l]=='REVIEWS':
            j=i+1
            while j<len(L) and (L[j].startswith('[IMG Avatar') or j<i+40 and not L[j].startswith('#') and len(out) and (L[j].startswith('[IMG') or len(L[j])>60 or True)):
                if L[j].startswith('#') or L[j] in('Ready to take your step into the digital world?','Set Your Site Free From Any Limits!','HosterDaddy Awards and Recommendations','Things We Don’t Accept') : break
                j+=1
                if j-i>36: break
            i=j;continue
    if 'countries/' in l or skip_re.match(l) or 'avatar' in l.lower(): i+=1;continue
    if len(l)>W: l=l[:W]+'…'
    out.append('%d %s'%(i+1,l)); i+=1
print('\n'.join(out))
