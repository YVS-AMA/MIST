"""Region definitions and sea/strait assignment for MIST. Boundaries are simplified boxes/polygons.
Usage: from regions import assign; primary, seas = assign(lat, lon)
For ships without a position set seas by hand (see AGENT.md)."""
import json
from shapely.geometry import box,Polygon,Point
from shapely.ops import unary_union
P='/mnt/user-data/outputs/black_sea_drone_attacks_map.html'
s=open(P).read()
i=s.index('const DATA = ')+13
D,e=json.JSONDecoder().raw_decode(s[i:])
B=lambda S,W,N,E:box(W,S,E,N)   # shapely uses x=lon,y=lat
def poly(*pts): return Polygon([(lo,la) for la,lo in pts])
MED='Mediterranean Sea'
# (name, kind, geometry, parent)  -- sea kinds, first match wins for primary sea
SEAS=[
("Sea of Azov",B(45.2,34.8,47.4,39.5),None),
("Sea of Marmara",B(40.3,27.0,41.1,29.9),None),
("Black Sea",B(40.9,27.4,47.1,41.9),None),
("Caspian Sea",B(36.5,46.5,47.2,54.5),None),
("Aegean Sea",B(35.0,23.0,41.0,28.0),MED),
("Adriatic Sea",B(39.7,12.0,45.9,19.9),MED),
("Ionian Sea",B(35.8,15.5,40.0,21.5),MED),
("Ligurian Sea",B(43.0,7.0,44.6,10.0),MED),
("Tyrrhenian Sea",B(38.0,9.5,43.5,16.2),MED),
("Alboran Sea",B(35.0,-5.5,36.8,-1.0),MED),
("Balearic Sea",B(38.0,-1.0,42.5,4.5),MED),
("Bay of Biscay",B(43.3,-10.0,48.5,-1.0),None),
("Red Sea",B(12.7,32.0,30.0,43.7),None),
("Gulf of Aden",B(10.5,43.0,14.8,51.2),None),
("Persian Gulf",poly((23.5,50.0),(23.9,52.0),(24.7,54.5),(25.4,55.6),(26.4,56.5),(27.3,56.3),(27.6,52.0),(30.8,50.0),(30.8,47.5),(24.5,47.5)),None),
("Gulf of Oman",B(22.3,56.2,27.4,62.5),None),
("Laccadive Sea",B(5.5,72.5,13.0,78.5),None),
("Arabian Sea",B(5.0,50.0,25.5,77.5),None),
("Andaman Sea",B(6.0,93.5,18.0,99.5),None),
("Bay of Bengal",B(5.0,80.0,22.5,95.0),None),
("Gulf of Thailand",B(6.5,99.5,13.8,103.8),None),
("South China Sea",B(-3.0,103.8,23.5,121.0),None),
("Java Sea",B(-8.0,105.0,-2.5,117.0),None),
("Yellow Sea",B(31.5,119.0,40.9,127.0),None),
("East China Sea",B(23.5,117.0,33.5,129.0),None),
("Sea of Japan",B(34.0,127.5,52.0,142.0),None),
("Sea of Okhotsk",B(43.0,135.0,62.0,157.0),None),
("Sulu Sea",B(5.5,118.5,12.0,122.5),None),
("Celebes Sea",B(0.0,119.0,7.0,126.5),None),
("Philippine Sea",B(5.0,122.0,35.0,142.0),None),
("Banda Sea",B(-8.5,122.0,-2.5,131.5),None),
("Timor Sea",B(-15.0,122.0,-8.5,131.0),None),
("Arafura Sea",B(-11.5,131.0,-5.5,141.5),None),
("Coral Sea",B(-25.0,143.0,-9.0,164.0),None),
("Tasman Sea",B(-48.0,147.0,-28.0,175.0),None),
("Skagerrak",B(57.0,7.5,59.2,11.5),None),
("Kattegat",B(55.5,10.3,57.7,12.8),None),
("Baltic Sea",B(53.5,9.8,66.0,30.5),None),
("English Channel",B(48.5,-5.8,51.2,1.8),None),
("Irish Sea",B(52.0,-6.2,54.8,-3.0),None),
("Celtic Sea",B(48.5,-11.5,52.2,-5.0),None),
("North Sea",B(51.0,-4.5,61.0,9.0),None),
("White Sea",B(64.0,32.0,68.0,44.0),None),
("Barents Sea",B(69.5,15.0,80.0,60.0),None),
("Norwegian Sea",B(62.0,-5.0,72.0,15.0),None),
("Kara Sea",B(66.0,55.0,81.0,100.0),None),
("Gulf of Mexico",B(18.0,-98.0,30.5,-81.0),None),
("Caribbean Sea",B(9.0,-88.0,22.0,-60.0),None),
("Gulf of Guinea",B(-2.0,-10.0,6.5,10.0),None),
("Bering Sea",unary_union([B(51.0,162.0,66.0,180.0),B(51.0,-180.0,66.0,-157.0)]),None),
(MED,B(30.0,-6.0,45.9,36.3),None),
]
STR=[
("Strait of Gibraltar",B(35.7,-6.3,36.3,-5.0)),("Strait of Dover",B(50.6,0.8,51.3,2.0)),
("Øresund",B(55.3,12.4,56.2,13.0)),("Great Belt",B(54.8,10.7,55.7,11.3)),
("Bosporus",B(40.9,28.9,41.3,29.3)),("Dardanelles",B(39.9,26.0,40.5,26.8)),
("Kerch Strait",B(44.8,36.3,45.5,37.0)),("Strait of Sicily",B(36.5,10.5,38.0,13.5)),
("Strait of Messina",B(37.9,15.4,38.4,15.8)),("Strait of Otranto",B(39.7,18.3,40.6,19.6)),
("Strait of Bonifacio",B(41.2,8.9,41.5,9.5)),
("Suez Canal",B(29.8,32.2,31.4,32.7)),("Gulf of Suez",B(27.5,32.3,30.0,34.2)),("Gulf of Aqaba",B(28.0,34.3,29.6,35.0)),
("Bab-el-Mandeb",B(12.0,42.5,13.3,44.0)),("Strait of Hormuz",B(25.5,55.5,27.2,57.2)),
("Palk Strait",B(9.0,79.0,10.3,80.0)),("Strait of Malacca",B(1.0,98.5,6.5,104.2)),
("Singapore Strait",B(1.1,103.4,1.5,104.3)),("Sunda Strait",B(-6.5,105.2,-5.5,106.2)),
("Lombok Strait",B(-9.0,115.4,-8.1,116.2)),("Makassar Strait",B(-4.0,116.5,2.0,119.5)),
("Luzon Strait",B(18.5,120.0,21.5,122.5)),("Taiwan Strait",B(22.5,117.0,26.5,121.0)),
("Korea Strait",B(33.0,127.5,35.5,130.5)),("Tsugaru Strait",B(41.0,139.8,41.8,141.2)),
("Torres Strait",B(-11.0,141.0,-9.2,144.0)),("Bass Strait",B(-41.0,143.5,-38.5,148.5)),
("Cook Strait",B(-41.7,173.8,-40.3,175.2)),("Mozambique Channel",B(-26.5,32.5,-10.5,46.0)),
("Strait of Magellan",B(-54.5,-75.0,-52.3,-68.0)),("Drake Passage",B(-64.0,-70.0,-56.0,-56.0)),
("Panama Canal",B(8.8,-80.0,9.5,-79.4)),("Florida Straits",B(23.5,-82.0,26.5,-79.0)),
("Yucatán Channel",B(21.0,-87.5,22.2,-84.5)),("Windward Passage",B(19.4,-74.6,20.4,-73.2)),
("Mona Passage",B(17.8,-68.6,18.8,-67.4)),("Strait of Juan de Fuca",B(48.0,-125.0,48.6,-122.5)),
("Denmark Strait",B(65.0,-31.0,68.5,-22.0)),("Hudson Strait",B(60.0,-78.0,64.0,-64.0)),
("Bering Strait",B(64.0,-171.0,66.5,-167.5)),
]
OCE=[("Arctic Ocean",lambda la,lo:la>66),("Southern Ocean",lambda la,lo:la<-60),
 ("Atlantic Ocean",lambda la,lo:-100<=lo<20),("Indian Ocean",lambda la,lo:20<=lo<147 and la<30),
 ("Pacific Ocean",lambda la,lo:True)]
def assign(la,lo):
    pt=Point(lo,la)
    prim=None;par=None
    for n,g,pa in SEAS:
        if g.contains(pt) or g.touches(pt): prim,par=n,pa;break
    if not prim:
        for n,f in OCE:
            if f(la,lo): prim=n;break
    out=[prim]+([par] if par else [])
    out+=[n for n,g in STR if g.contains(pt)]
    return prim,out
