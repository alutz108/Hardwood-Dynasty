/* ============ uniforms: home, away and classic for every team ============ */
/* Our own designs in school colors, with open-licensed lettering. No logos or maker marks.
   f chest lettering, n number font, ar 0 straight 1 arched 2 slanted 3 tall-middle arch, wd chest word (S school, N nickname, or text), sd side panel, A B C panel colors,
   b body, nc letters, ol outline, tr trim, t2 second trim, pt body pattern, pA its color, sh shorts body, nb no name on the back, nf plain numbers only */
const JF=__FONTS__;
const KW={"North Carolina A&T":"N.C. A&T","UT Rio Grande Valley":"UTRGV","Texas A&M-Corpus Christi":"ISLANDERS","Cal State Fullerton":"FULLERTON","Cal State Northridge":"CSUN","CSU Bakersfield":"BAKERSFIELD","Middle Tennessee":"MIDDLE TENN","Mississippi State":"MISS STATE","Maryland Eastern Shore":"UMES","North Carolina Central":"NC CENTRAL","South Carolina State":"SC STATE","Mississippi Valley State":"MVSU","Arkansas-Pine Bluff":"UAPB","Southeastern Louisiana":"SOUTHEASTERN","Southeast Missouri":"SEMO","Florida Gulf Coast":"FGCU","Central Connecticut":"CENTRAL","Fairleigh Dickinson":"FDU","California Baptist":"CAL BAPTIST","Houston Christian":"HOUSTON","Charleston Southern":"CSU","Jacksonville State":"JAX STATE","South Dakota State":"S. DAKOTA ST","North Dakota State":"NDSU","New Mexico State":"NEW MEXICO ST","Northwestern State":"NSU DEMONS","Stephen F. Austin":"SFA","Sacramento State":"SAC STATE","Purdue Fort Wayne":"FORT WAYNE","Loyola Marymount":"LMU","George Washington":"GW","Eastern Washington":"EASTERN","Northern Colorado":"UNC BEARS","Prairie View A&M":"PRAIRIE VIEW","Eastern Kentucky":"EASTERN KY","Northern Kentucky":"NORTHERN KY","Western Kentucky":"WESTERN KY","Southern Illinois":"SOUTHERN ILL","Northern Illinois":"NORTHERN ILL","Eastern Illinois":"EASTERN ILL","Western Illinois":"WESTERN ILL","Eastern Michigan":"EASTERN MICH","Central Michigan":"CENTRAL MICH","Western Michigan":"WESTERN MICH","Western Carolina":"W CAROLINA","Coastal Carolina":"COASTAL","East Texas A&M":"EAST TEXAS","UC Santa Barbara":"SANTA BARBARA","Abilene Christian":"ACU","Bethune-Cookman":"B-CU","William & Mary":"WM & MARY","Tennessee State":"TENN STATE","Boston University":"BOSTON U","Long Beach State":"LONG BEACH","Washington State":"WASHINGTON ST","Colorado State":"COLORADO ST","San Diego State":"SAN DIEGO ST","San Francisco":"USF","California":"CAL","Florida Atlantic":"FAU","Mount St. Mary's":"MOUNT","Miami (OH)":"MIAMI","Central Arkansas":"C ARKANSAS","Southern Indiana":"SOUTHERN IND","Grambling State":"GRAMBLING","Incarnate Word":"UIW"};
/* "all ; home ; away ; classic" */
const KD={
"Duke":"f:s n:s ar:1 sd:4 A:1 B:k ol:k t2:k;;;f:b n:b b:w sh:1 sd:1 A:1 ol:0",
"North Carolina":"f:c n:s sd:6 A:1 B:2 C:w ol:2 tr:1 t2:2 nc:1;;b:1 nc:w ol:2 A:w B:2 C:1;f:b n:b ar:0 b:w nc:1 ol:0 sd:3 A:1 B:2",
"NC State":"f:h n:b sd:4 A:1 B:k wd:STATE ol:k ar:0;;;f:b n:b ar:1 wd:NC_STATE sd:1 A:1 b:w nc:1 sh:1",
"Virginia":"f:a n:a sd:5 A:2 B:1 ol:2;wd:VIRGINIA;wd:CAVALIERS;b:2 nc:1 ol:w f:b n:b ar:1 wd:VIRGINIA sd:3 A:1 B:w",
"Virginia Tech":"f:h n:h sd:2 A:1 B:2 ol:2;wd:HOKIES;wd:VIRGINIA_TECH A:2 B:w;b:2 nc:w ol:1 f:b n:b wd:TECH ar:1",
"Clemson":"f:s n:s ar:1 sd:13 A:1 B:2 ol:2;;A:2 B:2;b:2 nc:1 ol:w f:b n:b sd:3 A:1 B:w",
"Florida State":"f:o n:o sd:14 A:1 B:2 ol:2;;A:2 B:1 wd:FLORIDA_ST;b:2 nc:1 ol:w f:b n:b wd:FLORIDA_STATE sd:2 A:1 B:w",
"Georgia Tech":"f:h n:h sd:2 A:1 B:2 ol:2 nc:2;wd:GEORGIA_TECH ol:1;b:2 nc:1 ol:w wd:TECH A:1 B:w;b:1 nc:w ol:2 f:p n:b ar:2 wd:Tech sd:1 A:2",
"Louisville":"f:h n:h sd:5 A:1 B:k ol:k;;wd:CARDS A:k B:w;f:b n:b ar:1 wd:LOUISVILLE b:1 nc:w ol:k sd:3 A:w B:k",
"Miami":"f:h n:h sd:2 A:2 B:1 ol:2;;b:1 nc:w ol:2 wd:CANES;b:2 nc:w ol:1 f:b n:b ar:1 sd:3 A:1 B:w",
"Notre Dame":"f:b n:b ar:1 sd:2 A:1 B:2 ol:2;wd:NOTRE_DAME;wd:IRISH;b:00843D nc:w ol:2 wd:IRISH sd:3 A:2 B:1",
"Pittsburgh":"f:y n:b ar:2 wd:Pitt sd:2 A:1 B:2 ol:2;;ol:0 nc:2;b:141E46 nc:B5985A ol:0 A:B5985A B:w tr:B5985A t2:w",
"SMU":"f:a n:a sd:4 A:1 B:2 ol:2;;wd:MUSTANGS;b:2 nc:w ol:1 f:b n:b ar:1 sd:2 A:1 B:w",
"Stanford":"f:t n:b sd:0 ol:0;;wd:STANFORD;f:b n:b ar:1 sd:3 A:1 B:k b:w sh:1",
"Syracuse":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;;ol:2 A:2 B:w;b:w nc:1 ol:2 f:b n:b ar:3 sd:3 A:1 B:2 sh:1",
"California":"f:y n:b ar:2 wd:Cal sd:2 A:1 B:2 ol:2;;ol:0 nc:2;b:2 nc:1 ol:w f:b n:b ar:1 wd:CALIFORNIA",
"Wake Forest":"f:o n:o sd:2 A:k B:1 ol:1 nc:k;;b:k nc:1 ol:w wd:DEACS A:1 B:w;b:CFB53B nc:k ol:w f:b n:b ar:1 sd:3 A:k B:w",
"Boston College":"f:s n:s ar:1 sd:2 A:1 B:2 ol:2;;wd:EAGLES;b:2 nc:1 ol:w f:b n:b",
"Illinois":"f:h n:b sd:5 A:1 B:2 ol:2 nc:1;;b:2 nc:w ol:1 A:1 B:w;b:1 nc:w ol:2 f:b n:b ar:2 sd:3 A:2 B:w",
"Indiana":"f:b n:b ar:1 nb:1 ol:0 tr:1 t2:w;sd:0 b:F7F3E8;sd:0;sd:15 A:1 B:w b:F7F3E8 sh:1",
"Iowa":"f:s n:b sd:2 A:k B:1 ol:1 nc:k;;b:k nc:1 ol:0 A:1 B:w;b:1 nc:k ol:w f:b n:b ar:1 wd:HAWKEYES pt:pin pA:k",
"Maryland":"f:h n:b sd:7 A:1 B:2 ol:2 t2:k tr:1;wd:MARYLAND nc:1;b:1 nc:w ol:k wd:TERPS f:y n:b ar:2 tr:k t2:2;b:2 nc:1 ol:k f:b n:b ar:1 sd:2 A:1 B:k tr:1 t2:k",
"Michigan":"f:b n:b ar:1 ol:2 sd:2 A:1 B:2;;ol:0 nc:2 A:2 B:w;b:2 nc:1 ol:w ar:3 sd:1 A:1 B:w",
"Michigan State":"f:h n:h sd:16 A:1 B:w ol:0;wd:SPARTANS;wd:MICHIGAN_ST;f:b n:b ar:1 b:w nc:1 wd:SPARTANS sd:3 A:1 B:9AA3A0",
"Minnesota":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;;wd:GOPHERS A:2 B:w;b:2 nc:1 ol:w f:b n:b",
"Nebraska":"f:o n:o sd:1 A:1 ol:0;;wd:HUSKERS A:w;f:y n:b ar:2 wd:Huskers b:w",
"Northwestern":"f:h n:h sd:17 A:1 B:k ol:k;;wd:WILDCATS A:k B:w;f:b n:b ar:1 sd:15 A:1 B:k",
"Ohio State":"f:b n:b ar:1 sd:2 A:1 B:A7ADB0 ol:0 t2:A7ADB0;;A:A7ADB0 B:w;b:A7ADB0 nc:1 ol:w wd:BUCKEYES sd:3 A:1 B:w",
"Oregon":"f:a n:a sd:18 A:2 B:1 ol:2;wd:OREGON;wd:DUCKS b:1 nc:2 ol:0 A:2 B:w;b:2 nc:1 ol:w f:b n:b ar:1 wd:OREGON sd:3 A:1 B:w",
"Penn State":"f:s n:b ar:1 sd:1 A:1 ol:0;;A:w;b:E9A0B9 nc:k ol:w f:b n:b wd:PENN_STATE sd:3 A:k B:w tr:k",
"Purdue":"f:s n:b ar:1 sd:2 A:k B:1 ol:1 nc:k;;b:k nc:1 ol:w A:1 B:w;b:1 nc:k ol:w f:b n:b wd:BOILERMAKERS sd:3 A:k B:w",
"Rutgers":"f:h n:h sd:5 A:1 B:k ol:k;;A:k B:w;f:b n:b ar:1 sd:3 A:1 B:k",
"UCLA":"f:b n:b ar:1 sd:2 A:1 B:2 ol:2;;wd:BRUINS ol:2 A:2 B:w f:y ar:2;b:8BB8E8 nc:w ol:2 sd:3 A:2 B:w",
"USC":"f:b n:b ar:0 sd:2 A:1 B:2 ol:2;wd:USC;wd:TROJANS A:2 B:w;b:2 nc:1 ol:w ar:1 wd:SO_CAL",
"Washington":"f:h n:h sd:5 A:1 B:2 ol:2;;wd:HUSKIES A:2 B:w;b:2 nc:1 ol:w f:b n:b ar:1",
"Wisconsin":"f:b n:b ar:1 sd:3 A:1 B:w ol:0;;A:w B:1;f:s wd:BADGERS b:w sh:1 sd:2 A:1 B:w",
"Arizona":"f:s n:b ar:1 sd:5 A:2 B:1 ol:1 nc:2;;b:2 nc:w ol:1 A:1 B:w;b:1 nc:w ol:2 f:b n:b sd:1 A:2 B:w",
"Arizona State":"f:h n:h sd:19 A:1 B:2 ol:2;wd:ARIZONA_ST;wd:SUN_DEVILS A:2 B:w;b:2 nc:1 ol:w f:b n:b ar:1 wd:SUN_DEVILS",
"Baylor":"f:h n:h sd:5 A:1 B:2 ol:2;;A:2 B:w;b:2 nc:1 ol:w f:b n:b ar:1 wd:BEARS sd:3 A:1 B:w",
"BYU":"f:h n:h ar:0 sd:4 A:1 B:0062B8 ol:0;wd:BYU;wd:COUGARS A:w B:0062B8;b:0057B8 nc:w ol:0 f:b n:b ar:1 wd:COUGARS sd:3 A:w",
"Cincinnati":"f:h n:h sd:18 A:1 B:k ol:k;;b:k nc:1 ol:w wd:BEARCATS A:1 B:w;b:1 nc:w ol:k f:b n:b ar:1 sd:3 A:k B:w",
"Colorado":"f:h n:h sd:2 A:k B:1 ol:1 nc:k;;b:k nc:1 ol:w wd:BUFFS A:1 B:w;b:1 nc:k ol:w f:b n:b ar:1 wd:COLORADO",
"Houston":"f:h n:h sd:4 A:1 B:0C2340 ol:0;;wd:COOGS A:w B:0C2340;b:1 nc:w ol:0 f:b n:b ar:2 wd:HOUSTON sd:3 A:w B:1",
"Iowa State":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;;wd:CYCLONES A:2 B:w;b:2 nc:1 ol:w f:b n:b wd:CYCLONES sd:3 A:1 B:w",
"Kansas":"f:t n:b ar:1 sd:4 A:1 B:2 ol:2 nc:1 tr:1 t2:2;;ol:2 A:2 B:w;b:2 nc:w ol:1 f:b n:b sd:2 A:1 B:w",
"Kansas State":"f:h n:h sd:5 A:1 B:A7A9AC ol:0;wd:K-STATE;wd:WILDCATS A:w B:A7A9AC;b:B7A1D6 nc:1 ol:w f:b n:b ar:1 wd:KANSAS_STATE sd:3 A:1 B:w tr:1",
"Oklahoma State":"f:s n:b ar:0 sd:2 A:1 B:k ol:k;wd:COWBOYS;wd:OKLAHOMA_ST A:k B:w;b:k nc:1 ol:w f:b n:b ar:1 wd:OSU",
"TCU":"f:h n:h sd:10 A:1 B:A7A9AC ol:0;;wd:FROGS A:w B:A7A9AC;f:b n:b ar:1 b:w sd:3 A:1 sh:1",
"Texas Tech":"f:h n:h sd:5 A:1 B:k ol:k;wd:TEXAS_TECH;b:k nc:w ol:1 A:1 B:w;b:1 nc:k ol:w f:b n:b ar:1 wd:RED_RAIDERS",
"UCF":"f:a n:a sd:4 A:k B:1 ol:1 nc:k;;b:k nc:1 ol:w wd:KNIGHTS A:1 B:w;b:1 nc:k ol:w f:b n:b ar:1",
"Utah":"f:h n:h sd:2 A:1 B:k ol:k;;wd:UTAH A:k B:w;f:b n:b ar:1 b:w sh:1 sd:3 A:1 B:k",
"West Virginia":"f:s n:b ar:1 sd:5 A:1 B:2 ol:2;;wd:MOUNTAINEERS A:2 B:w;b:2 nc:1 ol:w f:b n:b wd:WEST_VIRGINIA sd:3 A:1 B:w",
"Alabama":"f:s n:b ar:1 sd:2 A:1 B:A7A9AC ol:0;;A:w B:A7A9AC wd:ALABAMA;b:A7ADB0 nc:1 ol:w f:y ar:2 n:b wd:Bama sd:3 A:1 B:w",
"Arkansas":"f:s n:b ar:0 sd:20 A:1 B:w ol:k;wd:ARKANSAS;wd:RAZORBACKS A:w B:k;f:b n:b ar:1 wd:HOGS b:w sh:1 sd:1 A:1",
"Auburn":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;;ol:2 A:2 B:w;b:2 nc:1 ol:w f:b n:b wd:TIGERS sd:3 A:1 B:w",
"Florida":"f:h n:h sd:5 A:1 B:2 ol:2;;A:2 B:w wd:FLORIDA;b:2 nc:1 ol:w f:y ar:2 n:b wd:Gators sd:3 A:1 B:w",
"Georgia":"f:h n:h sd:2 A:1 B:k ol:k;;wd:BULLDOGS A:k B:w;b:k nc:1 ol:w f:b n:b ar:1",
"Kentucky":"f:o n:b sd:12 A:1 B:w ol:0;;A:w B:1;b:6E92B8 nc:w ol:1 f:b n:b ar:2 pt:denim sd:2 A:1 B:w tr:1",
"LSU":"f:h n:h sd:13 A:1 B:2 ol:2;b:2 nc:1 ol:w;wd:TIGERS A:2 B:2;b:w nc:1 ol:2 f:b n:b ar:1 sd:3 A:1 B:2 sh:2",
"Mississippi State":"f:s n:b ar:1 sd:2 A:1 B:A7A9AC ol:0;wd:STATE;wd:BULLDOGS A:w B:A7A9AC;f:y ar:2 n:b wd:State b:w sh:1",
"Missouri":"f:h n:h sd:13 A:k B:1 ol:1 nc:k;wd:MIZZOU;b:k nc:1 ol:w wd:MISSOURI A:1 B:1;b:1 nc:k ol:w f:b n:b ar:1 wd:TIGERS sd:3 A:k B:w",
"Oklahoma":"f:b n:b ar:1 sd:2 A:1 B:w ol:0;;wd:SOONERS A:w B:1;b:F4EBD0 nc:1 ol:0 f:y ar:2 wd:Sooners sd:3 A:1 B:w sh:1",
"Ole Miss":"f:y n:b ar:2 wd:Ole_Miss sd:2 A:1 B:2 ol:2 nc:1;;b:2 nc:w ol:1 A:1 B:w;b:8CB8DE nc:2 ol:w f:b n:b ar:1 wd:REBELS sd:3 A:1 B:w",
"South Carolina":"f:h n:h sd:5 A:1 B:k ol:k;wd:CAROLINA;wd:GAMECOCKS A:k B:w;b:k nc:w ol:1 f:b n:b ar:1 wd:CAROLINA",
"Tennessee":"f:h n:h sd:12 A:1 B:w ol:0 nc:1;;b:1 nc:w A:w B:1 wd:TENNESSEE;b:1 nc:w ol:0 f:b n:b ar:1 wd:VOLS sd:3 A:w",
"Texas":"f:s n:b ar:1 sd:0 ol:0;;wd:TEXAS;b:F4EBD0 nc:1 f:b n:b wd:LONGHORNS sd:3 A:1 B:w",
"Texas A&M":"f:s n:b ar:1 sd:2 A:1 B:A7A9AC ol:0;;wd:AGGIES A:w B:A7A9AC;f:b n:b b:w sh:1 sd:3 A:1 B:w",
"Vanderbilt":"f:h n:h sd:20 A:k B:1 ol:1 nc:k;;b:k nc:1 ol:w wd:VANDY A:1 B:w;b:1 nc:k ol:w f:b n:b ar:1 wd:COMMODORES",
"Butler":"f:b n:b ar:1 sd:2 A:1 B:A7A9AC ol:0;;wd:BULLDOGS;b:F4EBD0 nc:1 wd:BUTLER sd:3 A:1 B:w sh:1",
"UConn":"f:h n:b sd:4 A:1 B:E4002B ol:E4002B;;A:w B:E4002B;f:b n:b ar:1 wd:CONNECTICUT b:w sd:2 A:1 B:E4002B",
"Creighton":"f:s n:b ar:1 sd:5 A:1 B:9EC3E6 ol:0;;wd:BLUEJAYS A:w B:9EC3E6;f:y ar:2 n:b wd:Jays b:9EC3E6 nc:1 ol:w",
"DePaul":"f:h n:h sd:2 A:1 B:2 ol:2;;wd:BLUE_DEMONS A:2 B:w;f:b n:b ar:1 b:1 nc:w ol:2 sd:3 A:2 B:w",
"Georgetown":"f:s n:b ar:1 sd:4 A:1 B:k ol:1;b:A9ADB0 nc:1 ol:w;b:1 nc:w ol:A9ADB0 A:A9ADB0 B:w;b:A9ADB0 nc:1 ol:w f:b n:b wd:HOYAS sd:21 A:1 B:C8102E C:F2A900",
"Marquette":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;;ol:2 A:2 B:w;b:7FB2E5 nc:2 ol:1 f:b n:b sd:15 A:1 B:2",
"Providence":"f:o n:b sd:2 A:k B:A7A9AC ol:A7A9AC nc:k;;b:k nc:w ol:A7A9AC wd:FRIARS A:w B:A7A9AC;f:b n:b ar:1 b:w sh:k sd:3 A:k",
"Seton Hall":"f:b n:b ar:1 sd:2 A:1 B:A7A9AC ol:0;;wd:PIRATES A:w B:A7A9AC;f:y ar:2 n:b wd:Seton_Hall b:w sh:1",
"St. John's":"f:b n:b ar:1 sd:2 A:1 B:w ol:0;;A:w B:1;ar:2 wd:ST._JOHN'S b:w sh:1 sd:3 A:1 B:w",
"Villanova":"f:s n:b ar:0 sd:4 A:1 B:7FB2E5 ol:0;;wd:VILLANOVA A:7FB2E5 B:w;b:7FB2E5 nc:w ol:1 f:b n:b ar:1 wd:WILDCATS sd:3 A:1 B:w",
"Xavier":"f:h n:h sd:5 A:1 B:2 ol:2;;wd:MUSKETEERS A:2 B:w;b:2 nc:1 ol:w f:b n:b ar:1",
"Boise State":"f:h n:h sd:5 A:1 B:2 ol:2;;wd:BRONCOS A:2 B:w;b:2 nc:w ol:1 f:b n:b ar:1 wd:BOISE_STATE",
"Gonzaga":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;;ol:2 A:2 B:w;b:2 nc:w ol:1 f:b n:b wd:ZAGS sd:3 A:1 B:w",
"San Diego State":"f:h n:h sd:19 A:1 B:k ol:k;wd:SDSU;b:k nc:w ol:1 wd:AZTECS A:1 B:w;b:1 nc:w ol:k f:b n:b ar:1 wd:SAN_DIEGO_STATE",
"Oregon State":"f:h n:h sd:5 A:1 B:k ol:k;;b:k nc:1 ol:w wd:BEAVERS A:1 B:w;b:1 nc:k ol:w f:b n:b ar:1",
"New Mexico":"f:s n:b ar:1 sd:19 A:1 B:A7A9AC ol:A7A9AC;wd:LOBOS;wd:NEW_MEXICO A:w B:A7A9AC;b:00A7B5 nc:w ol:1 f:b n:b wd:LOBOS sd:19 A:1 B:w tr:1",
"UNLV":"f:h n:b sd:2 A:1 B:A7A9AC ol:A7A9AC;wd:UNLV;wd:REBELS nc:w ol:k A:A7A9AC B:w;f:b n:b ar:1 wd:REBELS b:1 nc:w ol:k sd:5 A:A7A9AC B:w",
"Hawaii":"f:a n:a sd:19 A:1 B:A7A9AC ol:0;;wd:HAWAII A:w B:A7A9AC;f:b n:b ar:1 b:w wd:RAINBOWS sd:21 A:1 B:FF7F00 C:FFD100",
"UTEP":"f:s n:b sd:19 A:1 B:2 ol:2;;wd:MINERS A:2 B:w;b:w nc:1 ol:2 f:b n:b ar:1 wd:TEXAS_WESTERN sd:3 A:1 B:2",
"Wyoming":"f:w n:b sd:2 A:1 B:2 ol:2;;ol:2 wd:COWBOYS A:2 B:w;b:2 nc:1 ol:w f:b n:b ar:1",
"Air Force":"f:a n:a sd:22 A:1 B:A7A9AC ol:0;;wd:FALCONS A:A7A9AC B:w;f:b n:b ar:1 b:A7ADB0 nc:1 ol:w",
"Memphis":"f:h n:h sd:13 A:1 B:A7A9AC ol:A7A9AC;;wd:TIGERS A:A7A9AC B:w;b:A7ADB0 nc:1 ol:w f:b n:b ar:1 wd:MEMPHIS_STATE sd:3 A:1 B:w",
"Wichita State":"f:h n:h sd:19 A:k B:1 ol:1 nc:k;wd:WICHITA_ST;b:k nc:1 ol:w wd:SHOCKERS A:1 B:w;b:1 nc:k ol:w f:b n:b ar:1 wd:SHOCKERS",
"Temple":"f:b n:b ar:1 sd:2 A:1 B:A7A9AC ol:0;;wd:OWLS A:w B:1;b:w nc:1 wd:TEMPLE sd:3 A:1 sh:1",
"Dayton":"f:h n:h sd:2 A:1 B:2 ol:2;;wd:FLYERS A:2 B:w;b:7FB2E5 nc:1 ol:w f:b n:b ar:1 sd:3 A:1 B:2",
"VCU":"f:h n:h sd:5 A:k B:1 ol:1 nc:k;;b:k nc:1 ol:w wd:RAMS A:1 B:w;b:1 nc:k ol:w f:b n:b ar:1",
"Davidson":"f:b n:b ar:1 sd:2 A:1 B:k ol:k;;wd:WILDCATS A:k B:w;b:w wd:CATS f:y ar:2 sh:1",
"Loyola Chicago":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;wd:LOYOLA;wd:RAMBLERS A:2 B:w;b:2 nc:1 ol:w f:b n:b wd:LOYOLA sd:15 A:1 B:w",
"Saint Louis":"f:h n:h sd:4 A:1 B:A7A9AC ol:0;;wd:BILLIKENS;f:b n:b ar:1 b:7FB2E5 nc:w ol:1",
"Saint Mary's":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;;wd:GAELS A:2 B:w;f:b n:b ar:1 b:w wd:SAINT_MARY'S",
"Saint Joseph's":"f:s n:b ar:1 sd:2 A:1 B:A7A9AC ol:0;wd:SAINT_JOSEPH'S;wd:HAWKS;f:y ar:2 n:b wd:Hawks b:A7ADB0 nc:1 ol:w",
"Loyola Marymount":"f:s n:b ar:1 sd:2 A:2 B:1 ol:2;;ol:2 wd:LIONS;b:w nc:2 ol:1 f:b n:b wd:LOYOLA sd:3 A:2 B:1",
"Princeton":"f:b n:b ar:1 sd:13 A:1 B:k ol:k nc:1;nc:k ol:1;b:k nc:1 ol:0 A:1 B:1 wd:TIGERS;b:1 nc:k ol:w sd:15 A:k B:1",
"Penn":"f:b n:b ar:1 sd:2 A:1 B:2 ol:2;;wd:QUAKERS A:2 B:w;b:2 nc:w ol:1 sd:3 A:1 B:w",
"Harvard":"f:t n:b ar:1 sd:2 A:1 B:k ol:0;;A:k B:w;f:b b:F4EBD0 nc:1 wd:HARVARD sd:3 A:1 B:k",
"Yale":"f:t n:b ar:1 sd:2 A:1 B:w ol:0;;wd:BULLDOGS;f:b b:F4EBD0 nc:1 wd:YALE sd:3 A:1",
"Drake":"f:s n:b ar:1 sd:2 A:1 B:A7A9AC;;wd:BULLDOGS;b:w f:b sh:1",
"Belmont":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;;wd:BRUINS A:2 B:w;b:2 nc:w ol:1 f:b",
"Murray State":"f:h n:h sd:5 A:1 B:2 ol:2;;wd:RACERS A:2 B:w;b:2 nc:1 ol:w f:b n:b ar:1",
"Indiana State":"f:b n:b ar:1 sd:2 A:1 B:w ol:0;;wd:SYCAMORES;b:7FB2E5 nc:w ol:1 wd:INDIANA_STATE sd:3 A:1 B:w",
"Navy":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;;wd:MIDSHIPMEN A:2 B:w;b:2 nc:1 ol:w f:b wd:NAVY",
"Army":"f:s n:b ar:1 sd:2 A:k B:2 ol:2 nc:k;;wd:BLACK_KNIGHTS nc:2 ol:0 A:2 B:w;b:A7ADB0 nc:k ol:2 f:b wd:ARMY",
"Grambling State":"f:h n:h sd:2 A:k B:2 ol:2 nc:k;;nc:2 ol:C8102E wd:TIGERS A:2 B:C8102E;b:2 nc:k ol:C8102E f:b n:b ar:1",
"Howard":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;;wd:BISON A:2 B:w;b:2 nc:w ol:1 f:b",
"Florida A&M":"f:h n:h sd:13 A:1 B:2 ol:2 nc:1;wd:FAMU;b:2 nc:1 ol:w wd:RATTLERS A:1 B:w;b:1 nc:w ol:2 f:b n:b ar:1 wd:FLORIDA_A&M",
"Southern":"f:h n:h sd:2 A:1 B:2 ol:2;;wd:JAGUARS A:2 B:w;b:2 nc:1 ol:w f:b n:b ar:1",
"Towson":"f:h n:h sd:13 A:k B:1 ol:1 nc:k;;b:k nc:1 ol:w wd:TIGERS A:1 B:1;b:1 nc:k ol:w f:b n:b ar:1 sd:3 A:k B:w",
"Loyola Maryland":"f:s n:b ar:1 sd:2 A:1 B:A6A6A6 ol:0;wd:LOYOLA;wd:GREYHOUNDS;b:A7ADB0 nc:1 ol:w f:b wd:LOYOLA",
"UMBC":"f:h n:h sd:7 A:C8102E B:2 ol:2 nc:k;;b:k nc:2 ol:w wd:RETRIEVERS;b:2 nc:k ol:C8102E f:b n:b ar:1",
"Morgan State":"f:h n:h sd:2 A:1 B:2 ol:2;;wd:BEARS b:2 nc:1 ol:w A:1 B:w;b:1 nc:w ol:2 f:b n:b ar:1",
"Mount St. Mary's":"f:s n:b ar:1 sd:2 A:1 B:2 ol:2;wd:THE_MOUNT;wd:MOUNT A:2 B:w;b:2 nc:1 ol:w f:b"};
function lxn(h){return lum(h);}
function yl(h){const x=g3Hex(h);return x[0]*.3+x[1]*.6+x[2]*.1;}
function kSplit(s){let b=-1;for(let i=0;i<s.length;i++)if(s[i]===' '&&(b<0||Math.abs(i-(s.length-1)/2)<Math.abs(b-(s.length-1)/2)))b=i;return [s.slice(0,b),s.slice(b+1)];}
function cdst(a,b){const x=g3Hex(a),y=g3Hex(b);return Math.hypot((x[0]-y[0])*.9,(x[1]-y[1])*1.2,(x[2]-y[2])*.6);}
function kParse(t,seg){const o={};(seg||"").trim().split(/\s+/).forEach(x=>{const i=x.indexOf(":");if(i>0)o[x.slice(0,i)]=x.slice(i+1).replace(/_/g," ");});return o;}
/* which: "h" home, "a" away, "c" classic */
function kitOf(t,w){const M=kitOf.m||(kitOf.m={}),ky=t.name+w+t.c1+t.c2;if(M[ky])return M[ky];const wh="F6F6F2",bk="111318",D=(KD[t.name]||"").split(";"),h=hstr(t.name),pick=(a,k)=>a[(h>>>(k*3))%a.length],own=!!KD[t.name],pl=c=>lxn(c)>.86;
 /* a sensible, slightly different uniform for everybody without a hand-made one */
 const c2w=pl(t.c2),gray="A7ADB0",B2=c2w?gray:t.c2;const F0=pick(["h","s","b","o","c","a","r","q","m","s","h","w"],0),A0={s:1,b:1,w:0,h:pick([0,0,1],2),o:0,c:pick([0,2],2),a:0,r:1,q:0,m:2}[F0]||0,G={f:F0,n:{s:"b",w:"b",c:"o"}[F0]||F0,ar:A0,sd:pick([1,2,2,3,4,5,5,10,14,17,18,19,20,22],1),A:"1",B:B2,ol:c2w?"0":pick(["2","2","0"],3)};
 const nk=(NICKS[t.name]||t.name),nk1=nk.length>12&&nk.includes(" ")?nk.split(" ").pop():nk,W={h:{b:"w"},a:{b:lxn(t.c1)<.66?"1":lxn(t.c2)<.5?"2":"1",wd:pick([1,0,1],4)?"N":"S"},c:{f:pick(["b","b","s","y"],5),n:"b",ar:1,sd:pick([3,3,15,2,1],2),b:pick(c2w||lxn(t.c2)<.18?["cr","cr",gray]:["2","2","cr"],3)}}[w];if(!own&&w==="c"&&W.f==="y")W.ar=2;
 const o={...G,wd:"S",...(own&&w!=="h"&&!/wd:/.test(D[0])?{}:{}),...(own?{}:W),...(own?{b:W.b}:{}),...kParse(t,D[0]),...kParse(t,D[{h:1,a:2,c:3}[w]])};if(own&&w==="a"&&!/wd:/.test(D[2]||"")&&!/wd:/.test(D[0]))o.wd="S";
 const C=(v,d)=>v===undefined?d:v==="0"||v===0?null:v==="1"?t.c1:v==="2"?t.c2:v==="w"?wh:v==="k"?bk:v==="g"?gray:v==="cr"?"F4EBD0":v,base=C(o.b),cand=[t.c1,t.c2,wh,bk],best=ex=>cand.filter(c=>c!==ex).sort((a,b)=>cdst(b,base)*(b===t.c1||b===t.c2?1.25:1)-cdst(a,base)*(a===t.c1||a===t.c2?1.25:1))[0];
 let num=C(o.nc);if(!num)num=w!=="a"?(cdst(t.c1,base)>.42&&(w==="h"||Math.abs(yl(t.c1)-yl(base))>.2)?t.c1:cdst(t.c2,base)>.42&&Math.abs(yl(t.c2)-yl(base))>.2?t.c2:yl(base)<.5?wh:bk):(cdst(t.c2,base)>.55&&!c2w&&yl(t.c2)-yl(base)>.32&&h%3?t.c2:yl(base)<.72?wh:best());if(cdst(num,base)<.34)num=lxn(base)<.5?wh:bk;
 let ol=C(o.ol);if(ol&&(cdst(ol,num)<.22||cdst(ol,base)<.12))ol=cand.concat(gray).find(c=>cdst(c,num)>.3&&cdst(c,base)>.25)||null;
 const vis=c=>c&&cdst(c,base)>.16?c:null;let A=C(o.A),B=C(o.B,B2),c3=C(o.C,wh);if(!vis(A))A=vis(num)?num:best(base);if(cdst(B||base,A)<.12)B=cdst(wh,A)>.3?wh:bk;
 let tr=vis(C(o.tr))||vis(A)||num,t2=C(o.t2)||B;if(cdst(t2,tr)<.12)t2=cdst(base,tr)>.2?base:wh;
 let s=o.wd;if(s==="S")s=(KW[t.name]||t.name);else if(s==="N")s=nk1;if(!"yp".includes(o.f))s=s.toUpperCase();if(own===false&&"yp".includes(o.f)&&w==="c")if(nk1.length>10&&(KW[t.name]||t.name).length>10||nk1.length>10&&/^[A-Z&. ]+$/.test(KW[t.name]||t.name)||nk1.length<=3){o.f='b';o.ar=1;s=(KW[t.name]||t.name).toUpperCase();}else s=(nk1.length<=10?nk1:KW[t.name]||t.name).replace(/\w\S*/g,q=>q[0].toUpperCase()+q.slice(1).toLowerCase());
 const sb=C(o.sh)||base;return M[ky]={w,t,base,num,trim:tr,t2,ol,word:s,f:o.f,n:o.n||"b",ar:+o.ar||0,sd:+o.sd||0,A,B,C:c3,pt:o.pt||"",pA:C(o.pA)||A,sb,nb:!!o.nb};}
/* who wears what: yours is your call, theirs is whatever does not clash */
function kitPair(u,o,home){let w=UI.kit;if(!["h","a","c"].includes(w))w=home?"h":"a";const K0=kitOf(u,w),opts=(lxn(K0.base)>.6?["a","c","h"]:["h","a","c"]).map(v=>kitOf(o,v)),k1=opts.find(k=>Math.abs(lxn(k.base)-lxn(K0.base))>.33&&cdst(k.base,K0.base)>.4)||opts.sort((x,y)=>cdst(y.base,K0.base)-cdst(x.base,K0.base))[0];return [K0,k1];}
function kitPick(){const A=ARC;return kitPair(A.u,A.o,A.home);}
/* ---- lettering */
const JFN=k=>`"HDJ ${k}","Saira Condensed","Arial Narrow",Arial,sans-serif`;
function kitFonts(cb){if(kitFonts.d){cb&&cb();return;}(kitFonts.q=kitFonts.q||[]).push(cb);if(kitFonts.l)return;kitFonts.l=1;const fin=()=>{kitFonts.d=1;const q=kitFonts.q;kitFonts.q=[];q.forEach(f=>f&&f());};if(!window.FontFace||!document.fonts){fin();return;}Promise.all(Object.keys(JF).map(k=>{const b=atob(JF[k]),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);const f=new FontFace("HDJ "+k,u.buffer);document.fonts.add(f);return f.load().catch(()=>0);})).then(fin,fin);}
/* one word or number with outline and arch, centered on x,y */
function kText(c,s,x,y,max,px,k,fill,ol,ar){const f=k.length===1?JFN(k):k,bold={b:.055,w:0}[k]||0,m=document.createElement("canvas"),q=m.getContext("2d");let p=px;q.font=`${p}px ${f}`;let w=q.measureText(s).width;const sc=Math.min(1,max/(w||1));if(sc<1){p=Math.max(px*.40,p*sc);q.font=`${p}px ${f}`;w=q.measureText(s).width;}const sx=Math.min(1,max/w),pad=Math.ceil(p*.45),H=Math.ceil(p*1.5);m.width=Math.ceil(w)+pad*2;m.height=H;q.font=`${p}px ${f}`;q.textBaseline="alphabetic";q.lineJoin="miter";q.miterLimit=3;const bl=H*.74,L=(col,lw)=>{q.strokeStyle="#"+col;q.lineWidth=lw;q.strokeText(s,pad,bl);};if(ol)L(ol,p*((s.length>3?.085:.125)+bold*1.6)+(s.length>3?px*.012:0));if(bold)L(fill,p*bold*1.5);q.fillStyle="#"+fill;q.fillText(s,pad,bl);
 const W=m.width,D=W*sx;c.save();c.translate(x,y);if(ar===2)c.rotate(-.10);const cy=H*.49;if(ar===1||ar===3){const R=ar===1?W*W/(8*Math.min(p*.62,W*.16)):0,st=2;for(let i=0;i<W;i+=st){const u=i/W*2-1,dy=ar===1?(1-u*u)*Math.min(p*.55,W*.13):0,hs=ar===3?1+.42*(1-u*u):1;c.drawImage(m,i,0,st,H,(i-W/2)*sx,-cy-dy+(ar===3?H*.74*(1-hs):0),st*sx+.7,H*hs);}}else c.drawImage(m,-D/2,-cy,D,H);c.restore();}
/* ---- side panel art: u runs front to back, top at the armpit. Empty pixels show the body color */
function kPanel(c,x,y,w,h,K,shorts){const {sd,A,B,C}=K,R=(a,b,X,Y)=>c.fillRect(x+a*w,y+X*h,(b-a)*w,(Y-X)*h),F=v=>c.fillStyle="#"+v,P=(a,v)=>{F(v);c.beginPath();a.forEach((p,i)=>i?c.lineTo(x+p[0]*w,y+p[1]*h):c.moveTo(x+p[0]*w,y+p[1]*h));c.closePath();c.fill();};c.save();c.beginPath();c.rect(x,y,w,h);c.clip();const s0=shorts?1:0;
 if(sd===1){F(A);R(.14,.86,0,1);}else if(sd===2){F(B);R(.14,.86,0,1);F(A);R(.24,.76,0,1);}else if(sd===3){F(A);R(.22,.38,0,1);R(.62,.78,0,1);F(B);R(.44,.56,0,1);}else if(sd===4){F(A);R(.38,.50,0,1);F(B);R(.52,.60,0,1);}
 else if(sd===5){const a=s0?.02:.40,b=s0?.98:.60,e=s0?-.04:.04;P([[a-.09,0],[b+.09,0],[1-e*.5,1],[e*.5,1]],B);P([[a,0],[b,0],[.92,1],[.08,1]],A);}
 else if(sd===6){F(A);R(0,1,0,1);const n=s0?4:4;for(let i=-1;i<=n;i++){const Y=i/n,d=1/n;P([[.5,Y],[.98,Y+d/2],[.5,Y+d],[.02,Y+d/2]],B);c.strokeStyle="#"+C;c.lineWidth=w*.022;c.beginPath();c.moveTo(x,y+Y*h);c.lineTo(x+w,y+(Y+d)*h);c.moveTo(x+w,y+Y*h);c.lineTo(x,y+(Y+d)*h);c.stroke();}}
 else if(sd===7){const q=4,z="F2C500";for(let j=0;j<q;j++){const Y=j/q,d=1/q;if((j+s0)%2){F("F6F6F2");R(0,1,Y,Y+d);F("C8102E");R(0,.5,Y,Y+d/2);R(.5,1,Y+d/2,Y+d);F("F6F6F2");R(.20,.30,Y+.02*d,Y+d*.48);R(.05,.45,Y+d*.20,Y+d*.30);R(.70,.80,Y+d*.52,Y+d*.98);R(.55,.95,Y+d*.70,Y+d*.80);F("C8102E");R(.70,.80,Y+d*.02,Y+d*.48);R(.55,.95,Y+d*.20,Y+d*.30);R(.20,.30,Y+d*.52,Y+d*.98);R(.05,.45,Y+d*.70,Y+d*.80);}else{for(let i=0;i<6;i++){F(i%2?"111318":z);R(i/6,(i+1)/6,Y,Y+d);}c.save();c.beginPath();c.moveTo(x,y+(Y+d)*h);c.lineTo(x,y+(Y+d*.72)*h);c.lineTo(x+w*.8,y+Y*h);c.lineTo(x+w,y+Y*h);c.lineTo(x+w,y+(Y+d*.28)*h);c.lineTo(x+w*.2,y+(Y+d)*h);c.closePath();c.clip();for(let i=0;i<6;i++){F(i%2?z:"111318");R(i/6,(i+1)/6,Y,Y+d);}c.restore();}}}
 else if(sd===10){c.lineWidth=w*.2;for(const [o,v] of[[.62,B],[.44,A]]){c.strokeStyle="#"+v;c.beginPath();c.moveTo(x+(o-.22)*w,y);c.bezierCurveTo(x+(o+.35)*w,y+h*.35,x+(o-.35)*w,y+h*.65,x+(o+.12)*w,y+h);c.stroke();}}
 else if(sd===12){const n=5,m=Math.round(n*h/w);for(let i=0;i<n;i++)for(let j=0;j<m;j++){F((i+j)%2?A:B);R(i/n,(i+1)/n+.004,j/m,(j+1)/m+.002);}}
 else if(sd===13){const n=s0?6:7;for(let i=0;i<n;i++){const Y=(i+.15)/n,d=1/n;P([[0,Y],[.62,Y+d*.30],[0,Y+d*.62]],i%2?B:A);P([[1,Y+d*.45],[.38,Y+d*.72],[1,Y+d*1.02]],i%2?A:B);}}
 else if(sd===14){F(A);R(.10,.90,0,1);const n=6;for(let i=0;i<n;i++){const Y=i/n,d=1/n;P([[.5,Y+d*.08],[.80,Y+d*.5],[.5,Y+d*.92],[.20,Y+d*.5]],B);P([[.5,Y+d*.30],[.64,Y+d*.5],[.5,Y+d*.70],[.36,Y+d*.5]],A);}}
 else if(sd===15){const n=9;for(let i=0;i<n;i++){F(i%2?B:A);R(.06+i*.88/n,.06+(i+1)*.88/n+.002,0,1);}}
 else if(sd===16){F(A);R(.06,.94,0,1);F(B);const n=5;for(let i=0;i<n;i++){const Y=i/n,d=1/n,t=.09,q=d*.13;R(.16,.84,Y+d*.08,Y+d*.08+q);R(.16,.16+t,Y+d*.08,Y+d*.92);R(.16,.64,Y+d*.92-q,Y+d*.92);R(.64-t,.64,Y+d*.40,Y+d*.92);R(.38,.64,Y+d*.40,Y+d*.40+q);R(.84-t,.84,Y+d*.08,Y+d*1.1);}}
 else if(sd===17){const n=7;for(let i=0;i<n;i++){F(i%2?B:A);const Y=i/n,q=.10+.05*(i%2);R(q,1-q,Y+.02,Y+1/n-.02);}}
 else if(sd===18){for(const [o,v] of[[.10,B],[0,A]])P([[.20+o,0],[.62+o,0],[.40+o,.42],[.72+o,.42],[.30+o,1],[.05+o,1],[.30+o,.55],[.02+o,.55]],v);}
 else if(sd===19){const n=6;for(let i=0;i<n;i++){const Y=i/n,d=1/n;P([[.08,Y+d],[.5,Y+d*.05],[.92,Y+d]],i%2?B:A);P([[.36,Y+d],[.5,Y+d*.55],[.64,Y+d]],i%2?A:B);}}
 else if(sd===20){const n=3;F(A);R(.40,.60,0,1);for(let i=0;i<n;i++){const Y=(i+.5)/n,d=.5/n;P([[.5,Y-d*.92],[.94,Y],[.5,Y+d*.92],[.06,Y]],B);P([[.5,Y-d*.74],[.82,Y],[.5,Y+d*.74],[.18,Y]],A);}}
 else if(sd===21){const L=[A,B,C,"111318",C,B],n=18;for(let i=0;i<n;i++){F(L[i%6]);R(.04,.96,i/n,(i+1)/n+.002);if(i%3===1){F(L[(i+2)%6]);for(let j=0;j<6;j++)if(j%2)R(.04+j*.153,.04+(j+1)*.153,i/n,(i+1)/n);}}}
 else if(sd===22){P([[.04,0],[.96,.18],[.96,.36],[.04,.18]],A);P([[.04,.24],[.96,.42],[.96,.52],[.04,.34]],B);P([[.04,.50],[.96,.68],[.96,.86],[.04,.68]],A);P([[.04,.74],[.96,.92],[.96,1],[.04,.84]],B);}
 c.restore();}
const KZ=[0,.34,.42,.52,.34,.50,.48,.52,.4,.4,.46,.4,.48,.52,.44,.54,.46,.46,.50,.50,.50,.46,.50];
/* body cloth: color, then pattern */
function kBody(c,w,h,K,col){c.fillStyle="#"+col;c.fillRect(0,0,w,h);if(K.pt==="pin"){c.fillStyle="#"+K.pA;c.globalAlpha=.55;for(let x=16;x<w;x+=34)c.fillRect(x,0,4,h);c.globalAlpha=1;}else if(K.pt==="denim"){for(let i=0;i<5200;i++){c.fillStyle=i%2?"rgba(255,255,255,.10)":"rgba(10,30,70,.12)";const x=(i*7919)%w,y=(i*104729)%h;c.fillRect(x,y,3,16+(i%5)*8);}}}
/* the whole sheet: ten players, two pairs of shorts, two sets of side panels and blank jerseys for the bench. 2 columns, 7 rows */
function hpJerseys(A,W){const cv=document.createElement("canvas"),cw=W/2,ch=W/5;cv.width=W;cv.height=Math.round(ch*7);const c=cv.getContext("2d"),cell=(cx,cy,f)=>{c.save();c.beginPath();c.rect(cx*cw,cy*ch,cw,ch);c.clip();c.translate(cx*cw,cy*ch);c.scale(cw/2048,ch/1024);f();c.restore();};
 const wc=A.gk.map(K=>{const m=document.createElement("canvas");m.width=460;m.height=260;const q=m.getContext("2d"),two=K.word.length>13&&K.word.includes(" ")&&K.f!=="c";if(two){const [a,b]=kSplit(K.word);kText(q,a,230,82,330,74,K.f,K.num,K.ol,K.ar===1?1:0);kText(q,b,230,166,390,96,K.f,K.num,K.ol,0);}else{const sp="yp".includes(K.f);kText(q,K.word,230,sp?140:K.ar===1?160:146,sp?410:400,sp?190:K.word.length<6?170:124,K.f,K.num,K.ol,K.ar);}return m;});
 const front=(K,ti,n)=>{c.drawImage(wc[ti],512-174,226,348,226);if(n!=="")kText(c,n,512,560,340,n.length>1?250:262,K.n,K.num,K.ol,0);};
 A.P.forEach((q,i)=>{const K=A.gk[q.team],n=String(jnum(q.p));cell(i%2,Math.floor(i/2),()=>{kBody(c,2048,1024,K,K.base);front(K,q.team,n);if(!K.nb)kText(c,q.p.ln.toUpperCase(),1536,250,372,84,K.f==="b"||K.f==="s"||K.f==="w"?"b":"o",K.num,null,0);kText(c,n,1536,K.nb?430:480,400,330,K.n,K.num,K.ol,0);});});
 A.gk.forEach((K,t)=>{cell(t,5,()=>{kBody(c,2048,1024,K,K.sb);});c.clearRect(t*cw,6*ch,cw/2,ch);c.save();c.translate(t*cw,6*ch);const KS=K.sb===K.base?K:{...K,A:cdst(K.A,K.sb)<.2?K.base:K.A,B:cdst(K.B,K.sb)<.12?K.base:K.B};kPanel(c,0,0,cw*.25,ch,K,false);kPanel(c,cw*.25,0,cw*.25,ch,KS,true);c.restore();c.save();c.beginPath();c.rect((t+.5)*cw,6*ch,cw*.5,ch);c.clip();c.translate((t+.5)*cw,6*ch);c.scale(cw/2048,ch/1024);kBody(c,1024,1024,K,K.base);c.drawImage(wc[t],512-174,226,348,226);c.restore();});return cv;}
/* the shader's share: rows 17 to 21 */
function kitPar(K,ti){const x=k=>g3Hex(k),same=K.sb===K.base;const wst=cdst(K.trim,K.sb)>.16?K.trim:K.base;return {j:[ti,K.sd?KZ[K.sd]||.4:0,K.sd?(KZ[K.sd]||.4)*.95:0],kx:[...x(K.trim),.17,...x(K.t2),.30,...x(wst),K.sd===5||K.sd===7||K.sd===6?.0:.30,...x(wst),same?0:1]};}
/* ---- a flat picture for menus */
function kitPic(t,w,W=132){const K=kitOf(t,w),id="kp"+(kitPic.n=(kitPic.n||0)+1);kitFonts(()=>{const go=(n)=>{const cv=document.getElementById(id);if(!cv){if(n<8)setTimeout(()=>go(n+1),60);return;}const c=cv.getContext("2d"),S=cv.width/200;c.setTransform(S,0,0,S,0,0);c.clearRect(0,0,200,250);const sh=()=>{c.beginPath();c.moveTo(56,8);c.quadraticCurveTo(62,60,100,64);c.quadraticCurveTo(138,60,144,8);c.lineTo(166,8);c.quadraticCurveTo(156,70,184,104);c.lineTo(180,242);c.lineTo(20,242);c.lineTo(16,104);c.quadraticCurveTo(44,70,34,8);c.closePath();};c.save();sh();c.clip();kBody(c,200,250,{...K,pt:K.pt==="denim"?"":K.pt},K.base);if(K.sd){c.save();c.translate(-26,100);kPanel(c,0,0,66,150,K,false);c.restore();c.save();c.translate(160,100);kPanel(c,0,0,66,150,K,false);c.restore();}c.lineJoin="round";c.strokeStyle="#"+K.t2;c.lineWidth=22;sh();const nk=()=>{c.beginPath();c.moveTo(56,8);c.quadraticCurveTo(62,60,100,64);c.quadraticCurveTo(138,60,144,8);c.moveTo(166,8);c.quadraticCurveTo(156,70,184,104);c.moveTo(34,8);c.quadraticCurveTo(44,70,16,104);};nk();c.stroke();c.strokeStyle="#"+K.trim;c.lineWidth=13;nk();c.stroke();const two=K.word.length>13&&K.word.includes(" ")&&K.f!=="c";if(two){const [w1,w2]=kSplit(K.word);kText(c,w1,100,92,108,23,K.f,K.num,K.ol,0);kText(c,w2,100,116,124,28,K.f,K.num,K.ol,0);}else kText(c,K.word,100,K.ar===1?112:106,"yp".includes(K.f)?134:126,"yp".includes(K.f)?58:K.word.length<6?50:38,K.f,K.num,K.ol,K.ar);kText(c,"23",100,178,110,82,K.n,K.num,K.ol,0);c.restore();c.lineWidth=1.5;c.strokeStyle="rgba(0,0,0,.35)";sh();c.stroke();};setTimeout(()=>go(0),0);});return `<canvas id="${id}" width="${W*2}" height="${W*2.5}" style="width:${W}px;height:${W*1.25}px;max-width:100%;display:block;margin:0 auto" role="img" aria-label="${esc(t.name)} ${KNM[w]} jersey"></canvas>`;}
const KNM={h:"Home",a:"Away",c:"Classic"};
function kitRow(t,W){return `<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:8px 0 14px">${["h","a","c"].map(w=>`<div style="text-align:center">${kitPic(t,w,W||104)}<div class="sm muted">${KNM[w]}</div></div>`).join("")}</div>`;}
