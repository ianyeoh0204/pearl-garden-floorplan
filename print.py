"""Build the three vector sheets from the standalone plan SVGs. Requires reportlab."""
import json,re,math
from pathlib import Path
from xml.etree import ElementTree as ET
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A3,landscape
from reportlab.lib.units import mm
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
data=json.loads(Path('src/layout.json').read_text())
w,h=landscape(A3)
c=canvas.Canvas('plans/floor-plans.pdf',pagesize=(w,h),invariant=1,pageCompression=1)
c.setTitle("Pearl Garden | Floor plans | Revision 02")
c.setAuthor("Pearl Garden")
dark='#193C3B';gray='#4E6763';green='#096C60';red='#9F4A23';hair='#CBD7D0'
R='Helvetica';B='Helvetica-Bold';S='Times-Roman'
if Path('/System/Library/Fonts/Avenir Next.ttc').exists():
 for f,n in [('Book',7),('Demi',2)]:pm.registerFont(TTFont(f,'/System/Library/Fonts/Avenir Next.ttc',subfontIndex=n))
 R='Book';B='Demi'
if Path('/System/Library/Fonts/Supplemental/Georgia.ttf').exists():
 pm.registerFont(TTFont('Georgia','/System/Library/Fonts/Supplemental/Georgia.ttf'));S='Georgia'
def element(e):
 tag=e.tag.split('}')[-1]
 if tag=='title':return
 if tag=='g' and e.get('transform','').startswith('translate(223 -809)'):return
 c.saveState()
 val=lambda name:float(e.get(name,'0'))
 for op,values in re.findall(r'(rotate|translate)\(([^)]+)\)',e.get('transform','')):
  nums=[float(i) for i in values.split()]
  if op=='translate':c.translate(*nums)
  else:c.rotate(*nums)
 f=e.get('fill','none');s=e.get('stroke','none')
 if f!='none':c.setFillColor(HexColor(f))
 if s!='none':c.setStrokeColor(HexColor(s));c.setLineWidth(val('stroke-width') or 1)
 if e.get('stroke-dasharray'):c.setDash(list(map(float,e.get('stroke-dasharray').split())))
 opts={'fill':int(f!='none'),'stroke':int(s!='none')}
 x,y=val('x'),val('y')
 if tag=='g' or tag=='svg':
  for child in e:element(child)
 elif tag=='rect':c.roundRect(x,y,val('width'),val('height'),val('rx'),**opts)
 elif tag=='ellipse':
  a,b,r,t=[val(i) for i in ['cx','cy','rx','ry']]
  c.ellipse(a-r,b-t,a+r,b+t,**opts)
 elif tag=='text':
  c.translate(x,y);c.scale(1,-1);c.setFont(B if val('font-weight')>550 else R,val('font-size')*.985)
  c.drawCentredString(0,0,e.text or '')
 elif tag=='polyline':
  pts=[tuple(map(float,v.split(','))) for v in e.get('points').split()]
  p=c.beginPath();p.moveTo(*pts[0])
  for pt in pts[1:]:p.lineTo(*pt)
  c.setLineCap(1);c.setLineJoin(1);c.drawPath(p,**opts)
 else:raise ValueError(tag)
 c.restoreState()
def line(x,y,xx,yy,color=hair,thick=.75):
 c.setLineWidth(thick);c.setStrokeColor(HexColor(color));c.line(x*mm,h-y*mm,xx*mm,h-yy*mm)
def t(x,y,string,size=12,font=R,col=dark,right=False,span=0):
 c.setFillColor(HexColor(col));c.setFont(font,size)
 if span:assert pm.stringWidth(string,font,size)<=span*mm,(string,span)
 (c.drawRightString if right else c.drawString)(x*mm,h-y*mm,string)
def para(x,y,s,width=139,fs=12.2,leading=5.65):
 for row in simpleSplit(s,R,fs,width*mm):
  t(x,y,row,fs,R,gray);y+=leading
 return y
def block(x,y,title,detail):
 t(x,y,title,11,B,green)
 return para(x,y+7.25,detail)
a=data['hall']
dims=[('Picture wall to sofa wall',a['width']),('TV wall to teal wall',a['tvToTeal']),('Balcony doors to sofa wall',a['width']+a['extension']),('TV wall to dining window wall',a['tvToTeal']+a['tealToDining'])]
details=[
 ("Fixed features","Start at the front door beside the sofa wall. The teal wall turns the corner towards the dining table and bedroom passage.",
 "BEDROOM ROUTE","The arrows follow the route from dining. Bedroom 3 is on the left and Bedroom 2 is straight ahead. Turn right for the shared bathroom and main bedroom.",
 "ENTRANCE TO VERIFY","The door position is confirmed. The outer gate, foyer edges and dark cabinet location need a continuous view from the landing into the apartment."),
 ("Current furniture","The long sofa is beside the kitchen. The loveseat sits against the teal wall and the glass table seats six. Personal items are omitted.",
 "WHAT STAYS","Keep the floor tiles, stepped ceiling, lights, grilles and air conditioners. The TV console, fitted storage, desks and L-shaped kitchen remain in place.",
 "WHAT IS STILL OPEN","Bedroom furniture is omitted here. Room outlines, windows, door swings and bathroom fittings are estimates. The dark cabinets are awaiting a location."),
 ("Proposed furniture","The long sofa moves to face the TV console. A narrow bench takes its old place by the kitchen. The loveseat and two dining chairs are set aside.",
 "TRY THE MOVE FIRST","Check the sofa arms against the curtain stack. Open the balcony grille, pull out the dining chairs and walk from the entrance to the kitchen.",
 "OPTIONAL ADDITIONS","The rug, coffee table, bench, lamp and plant are suggestions. The beds test possible footprints in the estimated rooms. Confirm the fit before ordering.")]
for index,(name,notes) in enumerate(zip(['fixed','current','proposed'],details)):
 c.setFillColor(HexColor('#fffdf8'));c.rect(0,0,w,h,fill=1,stroke=0)
 c.saveState();c.translate((9+505*.2)*mm,h-(9.5+979*.2)*mm);c.scale(.2*mm,-.2*mm)
 element(ET.parse('plans/'+name+'.svg').getroot());c.restoreState()
 line(249,12,249,285,hair)
 x=261;rr=404
 t(x,19,'PEARL GARDEN    /    REVISION 02',10.7,B,green)
 t(rr,19,'0%d   /   03'%(index+1),10.7,B,green,True)
 line(x,24,rr,24,green,1.3)
 t(x,40,notes[0],30,S,dark,span=141)
 t(x,50,'Non-corner     /     3 bedrooms     /     2 bathrooms',12.3,B)
 assert para(x,61,notes[1])<84
 line(x,84,rr,84)
 t(x,94,'PHOTO ESTIMATES',11,B,green)
 for k,(desc,cm) in enumerate(dims):
  y=105+9*k;t(x,y,desc,12.4,R);t(rr,y,'%.2f m'%(cm*.01),12.7,B,red,True);line(x,y+3,rr,y+3)
 assert para(x,144,'The drawing uses %.0f mm between grout lines. The estimated lower ceiling is %.2f m high. The 1,055 sq ft reference does not establish the foyer or balcony boundaries.'%(data['pitch']*10,data['lowerCeiling']/100),fs=11.7,leading=5.2)<166
 assert block(x,174,*notes[2:4])<205
 assert block(x,207,*notes[4:6])<239
 line(x,239,rr,239)
 for dx,yy,color,desc in [(x,249,dark,'Photo-based walls'),(x+72,249,'#728987','Inferred walls'),(x,258,red,'Estimated spans'),(x+72,258,green,('Confirmed route' if index==0 else 'Teal wall'))]:
  line(dx,yy-1.3,dx+6,yy-1.3,color,3.7);t(dx+9,yy,desc,10.4,R)
 line(x,266,rr,266)
 t(x,274,'A3 at 100%    /    1 to 50    /    Dimensions in metres',10.7,B,green)
 t(x,282,'Planning estimate only. Verify all sizes on site before renovation.',10.8,R,gray)
 c.showPage()
c.save()
