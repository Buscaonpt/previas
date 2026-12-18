import pandas as pd, json, re, sys
ZONA={'350','351','352','353','355','356','360','366','367','368','346','347','344','343'}
OK=re.compile(r'electrician|plumber|air conditioning (contractor|repair)|hvac|heating contractor|furnace|remodeler|general contractor|^contractor|painter|painting|dry wall|drywall|insulation|construction company|home builder|building firm|drainage|solar (energy )?(contractor|installer)|window installation|aluminum|electrical installation',re.I)
NOK=re.compile(r'auto|car |truck|charging|store|shop|supplier|warehouse|utility|swimming|wholesal|dealer|rental|school|appliance|petroleum|gas company',re.I)
CADEIAS=re.compile(r'leroy|worten|aki |bricomarch|radio popular|fnac|mediamarkt|staples|endesa|edp|galp|iberdrola|goldenergy',re.I)
BADMAIL=re.compile(r'^(info@gmail\.com|.*@portugalexplorer\.pt|recrutamento@.*|.*(unl\.pt|cicap|arbitragem|ezcode|isojofer|viswyss|telepac).*|.*\.(png|jpg|webp)|.*sentry.*|.*wixpress.*|.*example\.com)$',re.I)
def emails(s): return ', '.join(sorted({e.strip() for e in s.dropna() if not BADMAIL.match(e.strip())}))
existentes=json.load(open('existentes.json'))  # {'ids':[], 'tels':[], 'nomes':[]}
ids=set(existentes['ids']); tels=set(existentes['tels']); nomes=set(existentes['nomes'])
out=[]
for f,nome,pesq in [x.split('|') for x in sys.argv[1:]]:
    df=pd.read_excel(f)
    g=df.groupby('place_id',sort=False).agg(name=('name','first'),subtypes=('subtypes','first'),city=('city','first'),pc=('postal_code','first'),address=('address','first'),phone=('phone','first'),website=('website','first'),email=('email',emails),fb=('company_facebook','first'),ig=('company_instagram','first'),rating=('rating','first'),reviews=('reviews','first'),status=('business_status','first')).reset_index()
    for _,r in g.iterrows():
        tel=(r.phone if isinstance(r.phone,str) else '').replace('+351 ','')
        nm=re.sub(r'\W','',str(r['name']).lower())
        if r.place_id in ids or (tel and tel in tels) or nm in nomes: continue
        ids.add(r.place_id); 
        if tel: tels.add(tel)
        nomes.add(nm)
        site=r.website if isinstance(r.website,str) else ''
        social=r.fb if isinstance(r.fb,str) else (r.ig if isinstance(r.ig,str) else '')
        if re.search(r'facebook\.com|instagram\.com|portugalexplorer|linktr\.ee|olx\.pt|fixando|zaask|habitissimo',site): social=social or site; site=''
        sub=r.subtypes if isinstance(r.subtypes,str) else ''
        cat=sub.split(',')[0].strip()
        pc=str(r.pc)[:3] if pd.notna(r.pc) else ''
        motivo=''
        if pc not in ZONA: motivo='fora da zona'
        elif CADEIAS.search(str(r['name'])): motivo='cadeia'
        elif not OK.search(sub) or NOK.search(cat): motivo='não é do nicho ('+(cat or 'sem categoria')+')'
        elif r.status!='OPERATIONAL': motivo='fechado'
        elif not tel: motivo='sem telefone'
        p=40 if not site and not social else (30 if not site else 10)
        rv=r.reviews if pd.notna(r.reviews) else 0
        p+=25 if rv>=50 else 18 if rv>=20 else 12 if rv>=10 else 6 if rv>=5 else 0
        rt=r.rating if pd.notna(r.rating) else 0
        p+=15 if rt>=4.5 else 8 if rt>=4.0 else 0
        p+=10 if r.email else 0
        p+=10 if tel.startswith('9') else 0
        out.append(['2026-12-18',pesq,r['name'],cat,r.city if isinstance(r.city,str) else '',r.address if isinstance(r.address,str) else '',tel,site,r.email,social,float(rt) if rt else '',int(rv) if rv else '','https://www.google.com/maps/place/?q=place_id:'+r.place_id,p,'Sim: descartado' if motivo else 'Não','Outscraper: '+nome+(' | descartado: '+motivo if motivo else '')])
out.sort(key=lambda x:(x[14]!='Não',-x[13]))
json.dump(out,open('novas.json','w'),ensure_ascii=False)
for x in out:
    if x[14]=='Não': print(x[13],'|',x[2][:50],'|',x[3][:28],'|',x[4],'|',(x[7][:28] or ('redes' if x[9] else 'SEM SITE')),'|',x[8][:28])
print('total',len(out),'bons',sum(x[14]=='Não' for x in out))
from collections import Counter; print(Counter(x[15].split('descartado: ')[-1][:30] for x in out if x[14]!='Não').most_common(20))
