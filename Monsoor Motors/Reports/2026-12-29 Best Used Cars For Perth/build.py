"""Builds index.html (one self-contained page). Run: /opt/miniconda3/bin/python -I build.py
Perth prices are calculated here from research-notes/perth_prices_raw_listings.csv."""
import base64,csv,json,statistics as s,pathlib,io
from fontTools import subset
from fontTools.ttLib import TTFont
H=pathlib.Path(__file__).resolve().parent; MM=H.parent.parent
R=[r for r in csv.DictReader(open(H/'research-notes/perth_prices_raw_listings.csv')) if int(r['price'])<200000]
hy=lambda r:'hybrid' in (r['fuel']+r['variant']).lower()
di=lambda r:'diesel' in r['fuel'].lower()
pe=lambda r:not hy(r) and not di(r)
al=lambda r:True
def q(models,a,b,f=al):
    P=[r for r in R if r['model'].lower() in models and a<=int(r['year'])<=b and f(r)]
    p=sorted(int(r['price']) for r in P); Q=s.quantiles(p,n=4,method='inclusive') if len(p)>3 else [p[0],0,p[-1]]
    return dict(n=len(p),lo=Q[0],med=round(s.median(p)),hi=Q[2],km=round(s.median(int(r['km']) for r in P if r['km'])),u10=sum(x<10000 for x in p))
k=lambda x:f"${x/1000:.1f}K".replace('.0K','K')
AT='https://www.autotrader.com.au/for-sale/used/'
FEB='https://www.aada.asn.au/wp-content/uploads/2026/03/AIR_202602_Public.pdf'
MID='https://www.aada.asn.au/wp-content/uploads/2026/07/2026-Mid-Year-AIR.pdf'
AUG='https://www.aada.asn.au/wp-content/uploads/2026/09/2026.09.09-AADA-MR-State-v-state.pdf'
JUL='https://www.aada.asn.au/wp-content/uploads/2026/08/2026.08.10-AADA-MR-Used-Car-Market-Rebounds-July.pdf'
NOV='https://www.aada.asn.au/wp-content/uploads/2026/12/2026.12.09-AADA-MR-Demonstrator-Sales-Rise.pdf'
CE='https://www.carexpert.com.au/car-news/australias-best-selling-vehicles-in-2025-by-state-and-territory'
PK='https://www.pickles.com.au/used/search/cars/state/wa?filter=and%255B0%255D%255Bor%255D%255B0%255D%255Bsalvage%255D%3Dnon-Salvage'
RAC='https://rac.com.au/horizons/drive/buying-a-car-at-auction'
T_HYB='https://www.aada.asn.au/wp-content/uploads/2026/05/2026.05.12-MR-AADA-Used-Hybrid-and-PHEV-Market.pdf'
REC='https://www.vehiclerecalls.gov.au/recalls/rec-'
SEV='https://www.rover.infrastructure.gov.au/PublishedApprovals/SEVDetails/?id='
REG='https://www.rover.infrastructure.gov.au/PublishedApprovals/SEVApprovals/'
CHR=SEV+'bdb3e9c1-05b6-ef11-b8e8-00224893f91b'
a=lambda u,t:f'<a target="_blank" rel="noopener" href="{u}">{t}</a>'
trade=f'Mainly trade-ins and buying from the public. {a(RAC,"RAC says")} Manheim sells dealers\' surplus trade-ins, but we could not confirm its Perth stock of this model.'
def pick(n,extra=''): return f'Pickles, Bibra Lake: {a(PK,f"{n} listed on 29 December")}{extra}. Also trade-ins.'
def car(r,n,y,b,qq,d,dn,why,fast,buy,risk,tip,shot,band=None,bn=None):
    return dict(r=r,n=n,y=y,b=b,med=qq['med'],band=band or f"{k(qq['lo'])} to {k(qq['hi'])}",bn=bn or f"{qq['n']} Perth ads, middle {qq['km']:,} km",d=d,dn=dn,why=why,fast=fast,buy=buy,risk=risk,tip=tip,s=shot)
co=q(['corolla'],2014,2020,pe);ch=q(['corolla'],2017,2020,hy);ra=q(['rav4'],2013,2018,pe);rh=q(['rav4'],2019,2021,hy);cx=q(['cx-5'],2014,2018,pe)
m3=q(['3','mazda3'],2014,2018);hl=q(['hilux'],2010,2018);ca=q(['camry'],2018,2020,hy);cp=q(['camry'],2018,2020,pe);ci=q(['civic'],2012,2018);ja=q(['jazz'],2010,2018)
i3=q(['i30'],2012,2018,pe);ya=q(['yaris'],2012,2019);rn=q(['ranger'],2012,2018);cr=q(['c-hr'],2017,2020,hy);ou=q(['outlander'],2012,2018);cd=q(['cx-5'],2012,2018,di)
nat='national, Feb 2026'
C=[
car(1,'Toyota Corolla','2014 to 2020, petrol','Small car',co,'40.2 days',nat,
 f'{a(MID,"33,931 sold")} in Australia, January to June 2026, third of all used cars. Sales were down 13.4% on a year earlier.',
 f'The {a(FEB,"fastest of the ten top sellers")}. No Perth figure exists.',
 pick(26,', middle distance 59,995 km'),
 f'A {a(REC+"001320","fuel pump recall")} covers some 2013 to 2019 Toyotas, including Corolla. Check each VIN. It also has plenty of competition in Perth.',
 f'Automatic, under 150,000 km. Hybrids from 2017 to 2020 ask more: middle price {k(ch["med"])} across {ch["n"]} Perth ads.','perth-corolla'),
car(2,'Toyota RAV4','2013 to 2018, petrol','SUV',ra,'42.2 days',nat,
 f'{a(MID,"22,567 sold")} nationally, January to June 2026, up 5.2% while most models fell. It was also {a(CE,"WA&rsquo;s third best-selling new car in 2025")}.',
 f'{a(FEB,"Second fastest of the ten top sellers")}. No Perth figure exists.',
 pick(17,', 2017 to 2024 models')+f' The regular RAV4 Hybrid {a(REG,"has no current import entry")}, so buy it here, not from Japan.',
 f'High kilometres: the middle Perth ad has {ra["km"]:,} km, and cars over 150,000 km get less or no WA dealer warranty.',
 f'Lower-km petrol cars first. The 2019 to 2021 hybrid is wanted too, but the middle Perth price is {k(rh["med"])}.','perth-rav4'),
car(3,'Mazda CX-5','2014 to 2018, petrol only','SUV',cx,'45.6 days',nat,
 f'{a(MID,"19,162 sold")} nationally, January to June 2026, down 4.8%. It is a family SUV in the middle of our price range.',
 f'{a(FEB,"Third fastest of the ten top sellers")}. No Perth figure exists.',
 trade+f' Pickles had {a(PK,"only 4")}.',
 f'Never the diesel. ReDriven {a("https://redriven.com/reviews/mazda/cx-5/used-mazda-cx-5-ke-review/","strongly advises against it")}. A {a(REC+"005009","fuel pump recall")} covers some 2017 to 2019 petrol cars.',
 'Petrol automatic with service history and recalls cleared.','perth-cx5'),
car(4,'Mazda3','2014 to 2018, petrol','Small car',m3,'Not published','no recent figure',
 f'{a(MID,"28,701 sold")} nationally, January to June 2026, fourth of all used cars. Sales were down 13.1%.',
 'No recent public days-to-sell figure for this model, so it ranks below the CX-5.',
 trade,
 f'Low known risk in petrol form. CarsGuide says {a("https://www.carsguide.com.au/urban/mazda-3-101354","the diesel is the one to avoid")}.',
 'Petrol automatic. It is the lower-cost alternative when Corollas are too dear.','perth-mazda3'),
car(5,'Toyota HiLux','2010 to 2018','Ute',hl,'45.8 days',nat,
 f'The strongest WA evidence: {a(AUG,"second best-selling used car in WA")} aged 1 to 5 years (325 in August 2026), and {a(CE,"WA&rsquo;s top new vehicle in 2025")}, with 8,424 sold.',
 f'{a(FEB,"45.8 days")}, against 61.8 for the Ranger. No Perth figure exists.',
 pick(42,', middle distance 130,342 km'),
 f'Diesels first bought October 2015 to April 2020 were part of the {a("https://www.toyotaclassaction.com.au/williams/","$750 million diesel filter settlement")}. The money tied up per car is also high.',
 'One or two at a time. Check the diesel filter history on 2015 and later cars.','perth-hilux'),
car(6,'Toyota Camry Hybrid','2018 to 2020','Sedan',ca,'43.6 days','national, 2 to 4 years old',
 f'{a(MID,"22,131 Camrys sold")} nationally, January to June 2026 (all fuels), down 12.2%.',
 f'{a(FEB,"43.6 days")} for all Camrys aged 2 to 4 years, February 2026. These cars are older, so treat it as a guide.',
 pick(13,', all 2020 to 2025'),
 'No serious repeat fault found. We found no source on battery life, so get a hybrid battery check before buying.',
 f'If the price is too high, the petrol 2018 to 2020 Camry has a middle Perth price of {k(cp["med"])}.','perth-camry'),
car(7,'Honda Civic and Jazz','Civic 2012 to 2018, Jazz 2010 to 2018','Small car',ci,'30 to 32 days','national, 5 to 7 years old',
 f'Few to compete with: {ci["n"]} Civics and {ja["n"]} Jazzes at Perth dealers. Neither is in the national top 20, so volume is lower.',
 f'{a(FEB,"Civic 30.0 days, Jazz 31.9")} at 5 to 7 years old, February 2026. That is quicker than any top-ten seller.',
 trade,
 f'{a(REC+"000585","Fuel pump recalls")} cover some 2017 to 2021 Hondas. On older cars, reject any automatic that shudders or whines.',
 f'Buy when one turns up at the right price. Middle Jazz price is {k(ja["med"])}, from only {ja["n"]} ads.','perth-civic',bn=f"Civic: {ci['n']} Perth ads, middle {ci['km']:,} km"),
car(8,'Hyundai i30','2012 to 2018, petrol','Small car',i3,'46.1 days',nat,
 f'{a(MID,"24,717 sold")} nationally, January to June 2026, fifth of all used cars. It is the best fit for our budget buyers.',
 f'{a(FEB,"46.1 days")}. No Perth figure exists.',
 trade+f' Pickles had {a(PK,"only 2")}.',
 f'A {a(REC+"000601","fire recall")} covers 87,497 i30 and Elantra cars, and owners are told to park in the open. An {a("https://www.hyundaiengineclassaction.com.au/","engine class action")} is also running over some engines, including the 1.6 GDi from 2012 to 2016. Those are claims, not findings.',
 'Prefer the 2.0 petrol with the normal automatic. Do not sell one until the recall is cleared.','perth-i30'),
car(9,'Toyota Yaris','2012 to 2019','Small car',ya,'39.8 days','national, 5 to 7 years old',
 f'A cheap Toyota with little local competition: {ya["n"]} at Perth dealers. It is not in the national top 20.',
 f'{a(FEB,"39.8 days")} at 5 to 7 years old, February 2026, but 54.2 days at 2 to 4 years.',
 trade,
 'Smaller buyer pool than Corolla. We found no major fault source for these years.',
 'First-car buyers. Keep to the older, cheaper end.','perth-yaris'),
car(10,'Toyota C-HR Hybrid','Import: ZYX10, built Feb 2018 to Aug 2019','SUV',cr,'48.7 days','national, all C-HRs, 2 to 4 years old',
 f'The clearest import on this list, and {a(T_HYB,"used hybrids have held their value well")}. Perth dealers had only {cr["n"]} hybrids for sale, both 2020 models.',
 f'{a(FEB,"48.7 days")} for all C-HRs aged 2 to 4 years. There is no figure for older imported hybrids.',
 f'Japanese auctions. Confirm the {a(CHR,"register entry")}, workshop and import approval before bidding.',
 'A wrong code or build month may mean the car cannot be approved. The Perth price comparison rests on two ads.',
 'Sell the first three before ordering more.','perth-chr',band='$28K and $30K',bn='Only 2 Perth ads, both 2020')]
AV=[
('Ford Focus and Fiesta with PowerShift automatic','A $390.5 million settlement over the gearbox goes to court for approval in February 2027.','https://www.fordclaim.com.au/'),
('Mitsubishi Outlander, 2013 on',f'The {a(FEB,"slowest of the ten top sellers")} at 67.5 days, and a reviewer calls its CVT automatic an area of concern. We already have two, so do not add more.','https://redriven.com/reviews/mitsubishi/outlander/used-mitsubishi-outlander-review/'),
('Nissan X-Trail automatic, 2014 to 2018','CarsGuide calls the CVT automatic the main reliability issue. Perth dealers already have '+a(AT+'nissan/x-trail/wa/perth/2014-2018','56 for sale')+'.','https://www.carsguide.com.au/family/nissan-x-trail-101691'),
('Holden Captiva and Cruze','Captiva V6 timing chains stretch and automatics fail. CarsGuide also reports '+a('https://www.carsguide.com.au/car-reviews/holden-cruze-76190','automatic failures on the Cruze')+'.','https://www.carsguide.com.au/car-reviews/holden-captiva-78756'),
('Volkswagen Golf with DSG, to 2015','A gearbox recall covers 57,376 VW cars from 2008 to 2015.',REC+'001377'),
('Diesel Mazda CX-5 and Mazda3','The diesel CX-5 looks like a bargain, about '+f'${round((q(["cx-5"],2012,2018,pe)["med"]-cd["med"])/1000)},000 below petrol in '+a(AT+'mazda/cx-5/wa/perth/2012-2018','Perth ads')+'. ReDriven strongly advises against buying one.','https://redriven.com/reviews/mazda/cx-5/used-mazda-cx-5-ke-review/'),
('Jeep Cherokee, 2014 on','Reviewers report extreme oil use in the 2.4 engine, and there is a '+a(REC+'005956','tailgate fire recall')+'.','https://redriven.com/reviews/jeep/cherokee/used-jeep-cherokee-review/'),
('Nearly new 2025 cars','Dealers took 127 days on average to sell 2025 models in November 2026, and values fell for every fuel type.',NOV)]
IM=[
('Toyota C-HR Hybrid','Yes, narrow range','Code ZYX10, built February 2018 to August 2019. Entry expires 14 December 2027. Code ZYX11 has no entry.',CHR),
('Toyota Corolla Touring Hybrid','Yes','ZWE211W and ZWE219W, built September 2019 on. Entry expires 7 September 2027.',SEV+'deb1aa5a-a56d-ef11-a670-000d3ad0c85d'),
('Toyota Aqua','Late builds only','NHP10 built January to July 2021, or the newer shape from July 2021. Older ones only in mobility versions.',SEV+'cee65556-fed9-f011-8544-7ced8da2b527'),
('Toyota Harrier Hybrid','Yes','AXUH80 and AXUH85, built June 2020 on. Entry expires 26 October 2028.',SEV+'04281602-cd99-f011-b41c-00224897a93b'),
('Toyota Voxy and Noah Hybrid','Yes','80 series built January 2018 to December 2021. The 90 series has separate entries.',SEV+'1d690efb-6e4a-f011-877b-000d3ad0c06c'),
('Toyota Alphard and Vellfire Hybrid','Yes, narrow range','AYH30 built July 2019 to June 2023. Entry expires 16 December 2027.',SEV+'c47a114f-59bc-ef11-b8e8-00224893f91b'),
('Honda Vezel Hybrid','Yes','RU series built November 2013 to November 2021. Entry expires 29 September 2027.',SEV+'905c210e-d97e-ef11-ac21-000d3acbed23'),
('Honda Fit Hybrid','Yes','GP5 and GP6 built July 2017 to March 2020. Newer shapes have separate entries.',SEV+'ec2d9b64-d97e-ef11-ac21-000d3acbed23'),
('Nissan Serena Hybrid and e-Power','Yes, narrow range','C27 built January 2021 to October 2022. Entry expires 26 October 2028.',SEV+'6331006c-24b3-f011-bbd2-6045bdc3fd09'),
('Toyota HiAce','Mobility or campervan only','Genuine factory mobility vans must keep their equipment. Some importers '+a(REC+'006274','had to recall vans')+' over non-compliant wheelchair hoists or restraints. A plain cargo van has no entry.',SEV+'96d3421f-7b7c-ef11-ac20-000d3acb7e16'),
('Toyota Prius','Some versions only','All-wheel-drive and plug-in versions have entries. The ordinary front-wheel-drive Prius does not.',SEV+'47405cde-886e-f011-b4cc-002248123509'),
('Toyota Prius Alpha, Estima Hybrid, Sienta','Mobility or campervan only','No current entry for the ordinary versions.',REG),
('Toyota RAV4 Hybrid','No','No entry for the regular hybrid. The plug-in entry expired on 7 June 2026.',REG),
('Nissan Note e-Power','No','The entry expired on 27 January 2025.',REG),
('Mazda CX-5 diesel','No','No entry found.',REG)]
b64=lambda p,t:f'data:image/{t};base64,'+base64.b64encode(p.read_bytes()).decode()
T={'aada-aug-wa':('WA used sales and best sellers, August 2026',AUG),'aada-aug-fastest':('Fastest-selling used car in each state, August 2026',AUG),'aada-feb-days':('Top ten used models with days to sell, February 2026',FEB),'aada-feb-age':('Days to sell by age group, February 2026',FEB),'aada-mid-top20':('Top 20 used models, January to June 2026',MID),'aada-nov':('Latest national days to sell, November 2026',NOV),'aada-hybrid':('Top ten used hybrids, January to April 2026','https://www.aada.asn.au/wp-content/uploads/2026/05/2026.05.12-MR-AADA-Used-Hybrid-and-PHEV-Market.pdf'),'carexpert-wa':('WA best-selling new vehicles, 2025',CE),'carsguide-perth':('All used cars for sale in Perth',"https://www.carsguide.com.au/buy-a-car/used/wa/perth-location"),'rover-chr':('Government register entry for the C-HR Hybrid',CHR),'wa-warranty':('WA dealer warranty rules','https://www.consumerprotection.wa.gov.au/car-warranties'),'recall-tucson':('Hyundai Tucson fire recall',REC+'000603'),'recall-golf':('Volkswagen gearbox recall',REC+'001377'),'toyota-dpf':('Toyota diesel filter settlement','https://www.toyotaclassaction.com.au/williams/'),'pickles-wa':('Cars at Pickles in WA',PK),'ford-powershift':('Ford PowerShift settlement','https://www.fordclaim.com.au/')}
for key,n,u in [('corolla','Corolla 2017 to 2020','toyota/corolla/wa/perth/2017-2020'),('rav4','RAV4 2019 to 2021','toyota/rav4/wa/perth/2019-2021'),('cx5','CX-5 2012 to 2018','mazda/cx-5/wa/perth/2012-2018'),('mazda3','Mazda3 2010 to 2018','mazda/3/wa/perth/2010-2018'),('hilux','HiLux 2010 to 2018','toyota/hilux/wa/perth/2010-2018'),('camry','Camry 2018 to 2020','toyota/camry/wa/perth/2018-2020'),('civic','Civic 2012 to 2018','honda/civic/wa/perth/2012-2018'),('i30','i30 2010 to 2018','hyundai/i30/wa/perth/2010-2018'),('yaris','Yaris 2010 to 2019','toyota/yaris/wa/perth/2010-2019'),('chr','C-HR 2017 to 2020','toyota/c-hr/wa/perth/2017-2020'),('ranger','Ranger 2012 to 2018','ford/ranger/wa/perth/2012-2018')]: T['perth-'+key]=(f'Perth ads for {n}, 29 December 2026',AT+u)
S={x:dict(t=t,u=u,i=b64(H/f'shots/{x}.jpg','jpeg')) for x,(t,u) in T.items()}
bars=[['Corolla',40.2,1],['RAV4',42.2,1],['Mazda CX-5',45.6,1],['HiLux',45.8,1],['Hyundai i30',46.1,1],['Hyundai Tucson',49.2,0],['Mitsubishi Triton',59.0,0],['Isuzu D-Max',60.7,0],['Ford Ranger',61.8,0],['Outlander',67.5,0]]
data=json.dumps(dict(cars=C,avoid=AV,imp=IM,bars=bars,shots=S,gal=[x for x in T if not x.startswith('perth-') or x=='perth-ranger']),ensure_ascii=False).replace('</','<\\/')
f=TTFont(MM/'Brand Kit/00 Fonts/Montserrat-Variable.ttf'); o=subset.Options(); o.flavor='woff2'
z=subset.Subsetter(o); z.populate(unicodes=list(range(32,127))+[0xa0,0x2019,0x2212,0x2304]); z.subset(f); f.flavor='woff2'; bf=io.BytesIO(); f.save(bf)
t=(H/'template.html').read_text()
for x,y in {'__FONT__':base64.b64encode(bf.getvalue()).decode(),'__LOGO__':b64(MM/'Brand Kit/01 Logo/Monsoor-Logo-Horizontal-White.svg','svg+xml'),'__RN__':str(rn['n']),'__RK__':f"{rn['km']:,}",'__U10__':str(i3['u10']),'__I30N__':str(i3['n']),'__DATA__':data}.items(): t=t.replace(x,y)
(H/'index.html').write_text(t)
for c in C: print(c['r'],c['n'],c['y'],c['band'],c['bn'],c['med'])
print('ranger',rn,'outl',ou,'cx5 diesel',cd,'cx petrol 12-18',q(['cx-5'],2012,2018,pe)); print(len(t)//1024,'KB')
