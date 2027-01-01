/* Every emoji and interface icon of the site is shown as a CamDay library drawing (web/art*.js; the new ones are in art-icons.js).
   E: emoji → drawing, wherever an emoji is printed (questions, answers, word cards, lesson text, video pause questions, games).
   T: interface icon name (web/icons.js, AtomicIcons.ic) → drawing, so buttons and menus use the library too.
   Content files keep their emoji: the lesson videos are built from them and the answer keys compare them; only what is shown changes.
   Typographic marks inside sentences and sums (→ ← ☐ ● ▲ …) are not in E and stay text. */
(function () {
  if (typeof window === 'undefined') return;
  const E = {
    "👍":"symtick","👎":"symcross","✓":"symtick","✔":"symtick","✅":"symtick","☑":"symtick","✗":"symcross","✘":"symcross","❌":"symcross","✖":"symcross",
    "⭐":"star","★":"star","☆":"star","🌟":"star","✨":"sparkle","💫":"sparkle","❓":"symask","❔":"symask","❗":"exclaim","‼":"exclaim","⚠":"warning","🚫":"ban",
    "⛔":"ban","🛑":"stop","🚯":"litter","📵":"nophone","👉":"sympoint","👈":"arrowleft","👆":"arrowup","☝":"arrowup","👇":"arrowdown","🫳":"arrowdown",
    "✍":"symwrite","✏":"pencil","✎":"pencil","📝":"symwrite","🖊":"pen","🖋":"pen","✒":"pen","🖍":"crayon","🖌":"paint","➕":"plus","➖":"minus","➗":"divide",
    "✚":"plus","🟰":"equals","💲":"currency","💱":"exchange","🔟":"tenrod","💯":"hundred","🆕":"newsign","🆚":"versus","🆘":"sos","🆔":"idcard","🔚":"endsign",
    "🔙":"arrowleft","🔜":"symarrow","🔝":"arrowup","🔛":"symboth","🔰":"beginner","🔢":"numbers","🔤":"letters","🔠":"letters","🔣":"symbols","☰":"menubars",
    "🎧":"headphones","🎤":"microphone","🎙":"microphone","🔊":"volume","🔉":"volume","🔈":"volume","🔇":"mute","📢":"announcement","📣":"cheering","📯":"horn",
    "🎵":"music","🎶":"melody","🎼":"music","📻":"broadcast","📺":"tv","📽":"projector","🎬":"clapper","🎞":"clapper","🎥":"moviecamera","📷":"camera","📸":"camera",
    "📞":"phone","📱":"phone","📲":"phone","📟":"device","💻":"computer","🖥":"computer","⌨":"keyboard","🖱":"computermouse","🖨":"print","📡":"antenna","🛰":"satellite",
    "📶":"wifi","🔋":"battery","🪫":"battery","🔌":"plug","💡":"bulb","🔦":"torch","🕯":"candle","🪔":"lamp","🏮":"lantern","🔅":"dim","🔆":"bright","⏻":"switchon",
    "🎮":"videogame","🕹":"videogame","📼":"cassette","⌚":"smartwatch","⏱":"stopwatch","⏲":"stopwatch","⏰":"clock","🕰":"clock","🕛":"clock","🕐":"clock","🕒":"clock",
    "🕕":"clock","🕘":"clock","🕧":"clock","⏳":"hourglass","⌛":"hourglass","⏸":"sympause","⏹":"stop","▶":"play","◀":"arrowleft","⏯":"play","📖":"book",
    "📕":"book","📘":"book","📗":"book","📙":"book","📓":"notebook","📔":"notebook","📒":"notebook","📚":"books","📄":"paper","📃":"paper","🧻":"paper",
    "📜":"manuscript","📰":"article","🗞":"article","📋":"clipboard","🗒":"notebook","📑":"paper","📁":"folder","📂":"folder","🗂":"folder","🗃":"folder",
    "🗄":"folder","📇":"card","🪪":"idcard","🏷":"price","🔖":"bookmark","📌":"pushpin","📍":"pin","📎":"paperclip","✂":"scissors","📏":"ruler","📐":"ruler",
    "🧮":"abacus","📊":"data","📈":"chartup","📉":"chartdown","🗓":"calendar","📅":"calendar","📆":"calendar","✉":"envelope","📧":"envelope","💌":"envelope",
    "📮":"envelope","📦":"box","🎒":"backpack","🎓":"gradcap","🏫":"school","🖼":"painting","🎨":"paint","🧾":"receipt","💼":"briefcase","🗳":"vote","🪧":"protest",
    "🔬":"microscope","🔭":"telescope","🧪":"testtube","⚗":"lab","🧫":"lab","🧬":"dna","🦠":"germs","🧲":"magnet","⚖":"panbalance","🌡":"thermometer",
    "🩺":"stethoscope","💊":"pill","💉":"vaccine","🩹":"plaster","🩸":"blood","🩻":"xray","🫁":"lungs","🫀":"heart","🧠":"brain","🦴":"bones","🦷":"tooth",
    "🔧":"wrench","🔨":"hammer","🛠":"wrench","⚒":"hammer","⛏":"pickaxe","🪓":"axe","🔩":"ironnail","⚙":"cogwheel","🧰":"toolbox","🗜":"squashed","🪝":"hook","⛓":"chain",
    "🔗":"chain","🪢":"rope","🧵":"thread","🧶":"wool","🪡":"needle","🧷":"needle","🔑":"key","🗝":"key","🔒":"lock","🔐":"lock","🔓":"unlock","🔍":"magnifier",
    "🔎":"magnifier","🧭":"compass","🗺":"map","🌐":"globe","🧯":"firstaidkit","⛑":"helmet","🪖":"helmet","🦺":"reflective","🥽":"goggles","🤿":"goggles","🪜":"ladder",
    "🪣":"bucket","🧹":"broom","🧽":"sponge","🧼":"soap","🧴":"bottle","🧂":"salt","🫙":"jar","🪤":"trap","🔪":"knife","🗡":"knife","⚔":"swords","🛡":"shield",
    "💣":"crash","🧨":"fireworks","🪄":"magic","🔮":"magic","🎰":"dice","🎲":"dice","🧩":"puzzle","🪀":"toy","🪁":"kite","🎯":"target","☀":"sun","🌞":"sun",
    "🌤":"sunnyintervals","⛅":"cloudy","🌥":"cloudy","☁":"cloud","🌦":"lightshowers","🌧":"rainy","⛈":"thunderstorm","🌩":"lightning","⚡":"lightning",
    "🌨":"snow","❄":"snow","☃":"snow","⛄":"snow","🌬":"windy","💨":"windy","🌪":"typhoon","🌀":"typhoon","🌫":"fog","🌈":"rainbow","☔":"umbrella","☂":"umbrella",
    "🌂":"umbrella","💧":"water","💦":"splash","🌊":"sea","🫧":"bubbles","🔥":"fire","🧊":"icecube","🌋":"volcano","⛰":"mountain","🏔":"mountain","🗻":"mountain",
    "🏜":"desert","🏝":"island","🏖":"beach","🏞":"park","🌍":"globe","🌎":"globe","🌏":"globe","🪐":"planet","🌑":"moonnew","🌒":"moonwaxcrescent","🌔":"moonwaxgibbous","🌖":"moonwangibbous","🌓":"moonfirstquarter","🌗":"moonlastquarter",
    "🌘":"moonwancrescent","🌕":"moonfull","🌙":"moon","🌜":"moon","🌚":"moon","☄":"comet","🌌":"constellation","🌠":"comet","🚀":"rocket","🛸":"ufo","🌅":"dawn","🌄":"dawn",
    "🌇":"sunset","🌆":"sunset","🌃":"night","🌉":"bridge","🏙":"urban","🪨":"rock","🗿":"rock","🧱":"brick","🪵":"log","🟫":"soil","🕳":"hole","💎":"diamond",
    "🪙":"coin","💰":"moneybag","💵":"currency","💷":"currency","💶":"currency","💴":"currency","💸":"spend","💳":"card","🌱":"seedling","🌿":"sprig","🪴":"potplant",
    "🌳":"tree","🌲":"tree","🌴":"palm","🎋":"bamboo","🎍":"bamboo","🌵":"cactus","🍃":"leaf","🍂":"leaf","🍁":"leaf","🍀":"leaf","☘":"leaf","🌾":"wheat",
    "🌸":"blossom","🌼":"flower","🌻":"flower","🌷":"flower","🌹":"flower","🌺":"flower","🥀":"wilt","💐":"bouquet","🪷":"flower","🍄":"mushroom","🌰":"nut",
    "🪺":"nest","🪸":"coral","🐚":"shell","🍎":"apple","🍏":"apple","🍐":"pear","🍊":"orange","🍋":"lemon","🍌":"banana","🍉":"watermelon","🍇":"grapes",
    "🍓":"strawberry","🫐":"blueberries","🍒":"cherry","🍑":"peach","🥭":"mango","🍍":"pineapple","🥥":"coconut","🥝":"kiwi","🍅":"tomato","🫒":"olive",
    "🥑":"avocado","🥦":"broccoli","🥬":"lettuce","🥒":"cucumber","🌶":"pepper","🫑":"pepper","🌽":"corn","🥕":"carrot","🥔":"potato","🧅":"onion","🧄":"onion",
    "🫘":"bean","🫛":"peas","🥜":"nut","🍞":"bread","🥐":"bread","🥖":"bread","🫓":"bread","🥨":"bread","🥞":"pancake","🧈":"butter","🧀":"cheese","🥚":"egg",
    "🍳":"cooking","🥩":"meat","🍗":"chicken","🍖":"chicken","🍔":"burger","🍟":"chips","🍕":"pizza","🥪":"sandwich","🌭":"burger","🍝":"noodles","🍜":"noodles",
    "🍲":"soup","🥣":"bowl","🥗":"salad","🍚":"rice","🍙":"rice","🍱":"lunch","🍢":"skewer","🍤":"shrimp","🦐":"shrimp","🍣":"rice","🥟":"dumpling","🍦":"icecream",
    "🍨":"icecream","🍧":"icecream","🍰":"cake","🎂":"cake","🧁":"cake","🥧":"pie","🍮":"dessert","🍭":"sweets","🍬":"sweets","🍫":"chocolate","🍿":"popcorn",
    "🍩":"cookie","🍪":"cookie","🥛":"milk","🍼":"bottle","☕":"hotdrink","🫖":"teapot","🍵":"hotdrink","🧃":"juice","🥤":"strawcup","🧋":"strawcup","🍹":"juice","🍶":"cup","🫗":"pour",
    "🥫":"can","🍯":"honey","🍽":"plate","🍴":"cutlery","🥄":"spoon","🥢":"chopsticks","🍾":"bottle","🐶":"dog","🐕":"dog","🦮":"dog","🐩":"dog","🐱":"cat","🐈":"cat",
    "😾":"cat","🐭":"mouse","🐁":"mouse","🐹":"hamster","🐰":"rabbit","🐇":"rabbit","🦊":"fox","🐻":"bear","🐻‍❄":"polarbear","🐼":"panda","🐨":"koala","🐯":"tiger",
    "🐅":"tiger","🦁":"lion","🐮":"cow","🐄":"cow","🐂":"cow","🐃":"cow","🐷":"pig","🐖":"pig","🐸":"frog","🐵":"monkey","🐒":"monkey","🙈":"monkey","🙊":"monkey",
    "🦧":"monkey","🐔":"hen","🐓":"rooster","🐣":"chick","🐤":"chick","🐥":"chick","🐦":"bird","🦜":"parrot","🕊":"dove","🦅":"eagle","🦉":"owl","🦆":"duck",
    "🦢":"swan","🐧":"penguin","🦚":"peacock","🦤":"bird","🪽":"feather","🪶":"feather","🦇":"bat","🐺":"wolf","🐗":"pig","🐴":"horse","🐎":"horse","🦄":"unicorn",
    "🦓":"zebra","🦒":"giraffe","🦌":"deer","🐘":"elephant","🦏":"rhino","🦛":"hippo","🐪":"camel","🐫":"camel","🦘":"kangaroo","🐑":"sheep","🐏":"sheep","🐐":"goat",
    "🐆":"cheetah","🐢":"tortoise","🐍":"snake","🦎":"lizard","🐊":"crocodile","🦕":"dinosaur","🦖":"dinosaur","🐉":"dragon","🐲":"dragon","🐳":"whale","🐋":"whale",
    "🐬":"dolphin","🦈":"shark","🐟":"fish","🐠":"fish","🐡":"fish","🐙":"octopus","🦑":"octopus","🦀":"crab","🦞":"lobster","🪼":"jellyfish","🐌":"snail",
    "🐛":"caterpillar","🦋":"butterfly","🐜":"ant","🐝":"bee","🐞":"ladybird","🪲":"beetle","🦗":"cricket","🕷":"spider","🕸":"web","🦂":"scorpion","🦟":"mosquito",
    "🪰":"housefly","🪱":"worm","🐾":"footprint","👣":"footprint","🦔":"hedgehog","🐿":"squirrel","👦":"boy","🧒":"boy","👧":"girl","👶":"baby","🧑":"adult","👨":"father",
    "👩":"mother","🧓":"grandpa","👴":"grandpa","👵":"grandma","🧔":"father","👱":"adult","👤":"silhouette","👥":"people","🧑‍🤝‍🧑":"people","👫":"people",
    "👬":"people","👭":"people","👪":"family","👨‍👩‍👧":"family","👨‍👩‍👧‍👧":"family","👨‍👦":"family","🧍":"person","🧎":"kneel","🙇":"bow","🤷":"shrug",
    "🙋":"raisehand","🙅":"ban","🙆":"symtick","🙆‍♀":"symtick","💁":"adult","🧘":"calm","🧑‍🏫":"teacher","👩‍🏫":"teacher","👨‍🏫":"teacher","🧑‍⚕":"nurse",
    "👩‍⚕":"nurse","🧑‍🔬":"scientist","👩‍🔬":"scientist","🧑‍🍳":"chef","👨‍🍳":"chef","👩‍🍳":"chef","🧑‍🚒":"firefighter","🧑‍🚀":"astronaut","👩‍🚀":"astronaut",
    "🧑‍✈":"pilot","👩‍✈":"pilot","🧑‍🌾":"farmer","👨‍🌾":"farmer","🧑‍💼":"business","👩‍💼":"business","🧑‍💻":"computer","👨‍💻":"computer","🧑‍🔧":"mechanic",
    "👩‍🔧":"mechanic","🧑‍🎨":"paint","🧑‍🎤":"sing","🧑‍⚖":"judge","👩‍⚖":"judge","👨‍⚖":"judge","👷":"builder","🕵":"detective","🦸":"hero","🦹":"villain",
    "🧙":"sorcerer","🧚":"fairy","🧞":"genie","👻":"ghost","💀":"skull","☠":"skull","🤖":"robot","🤵":"formal","💃":"dance","🕺":"dance","🫃":"pregnant",
    "🤰":"pregnant","💇":"hairdresser","🤳":"selfie","🧑‍🦯":"adult","🏃":"run","🏃‍♀":"run","🏃‍♂":"run","🚶":"walk","🚶‍♀":"walk","🧗":"climb","🤸":"gymnast",
    "🤸‍♀":"gymnast","🏊":"swim","🚣":"canoe","🏄":"surf","🚴":"bike","🚵":"bike","🏇":"horse","🏋":"strength","🤼":"wrestling","🤾":"ball","🏂":"snowboard",
    "⛷":"ski","🎿":"ski","⛸":"iceskate","🛷":"sleigh","🛹":"skateboard","🛴":"scooter","🧑‍🦽":"wheelchair","👀":"eyes","👁":"eyes","👂":"ears","👃":"nose",
    "👄":"mouth","👅":"tongue","🦵":"leg","🦶":"feet","💪":"strong","🦾":"arm","✋":"hands","🖐":"hands","🤚":"hands","👋":"wave","👏":"clap","🙌":"celebrate",
    "🙏":"please","🤲":"hands","🫶":"heart","🤝":"cooperate","✊":"fist","👊":"fist","🤞":"hope","👌":"okhand","🤏":"pinch","🫸":"push","🫷":"pull","🗣":"speak",
    "💬":"talkbubble","💭":"thoughtbubble","🗨":"talkbubble","😀":"happy","😃":"happy","😄":"happy","😁":"happy","😊":"happy","🙂":"happy","😉":"wink","😍":"happy",
    "🤩":"amazed","😎":"sunglasses","😋":"delicious","😝":"happy","😂":"hilarious","🤣":"hilarious","🥲":"relieved","😇":"kind","🤗":"hug","🤔":"symask",
    "🧐":"observe","🤨":"confused","😐":"neutral","😑":"neutral","😶":"quiet","🤫":"quiet","🤐":"quiet","🙄":"annoyed","😒":"annoyed","😏":"grin",
    "😬":"embarrassment","😳":"embarrassment","😮":"surprised","😲":"amazed","😯":"surprised","😮‍💨":"relieved","😴":"sleep","💤":"sleep","🥱":"tired","😪":"tired",
    "😩":"exhausted","😫":"exhausted","😓":"stressed","😔":"sad","😞":"disappointed","😟":"anxious","🙁":"sad","😢":"cry","😭":"cry","😥":"sad","😰":"anxious",
    "😨":"terror","😱":"terror","😤":"proud","😠":"furious","😡":"furious","🤬":"furious","🥺":"please","😣":"stressed","😖":"stressed","🥵":"hot","🥶":"cold",
    "🤧":"sneeze","🤒":"ill","🤕":"injured","😷":"mask","🤢":"ill","🤮":"ill","😵":"dizzy","😵‍💫":"dizzy","🫨":"tremble","🫠":"hot","🤑":"wealthy","🥳":"celebrate",
    "😌":"relieved","❤":"heart","💚":"heartgreen","💙":"heartblue","💛":"heartyellow","🤍":"heartempty","🩷":"heartpink","🩶":"heartgrey","🧡":"heartorange","💜":"heartpurple","🖤":"heartblack","💗":"heart",
    "💖":"heart","💓":"heart","💞":"heart","💕":"heart","💝":"gift","💔":"heart","👕":"tshirt","👚":"tshirt","👖":"trousers","👗":"dress","🧥":"coat","🥼":"coat",
    "🧣":"scarf","🧤":"glove","🧦":"socks","👟":"trainers","👞":"shoes","🩰":"shoes","🥾":"boots","👢":"boots","🩴":"sandal","🧢":"cap","👒":"hat","🎩":"hat",
    "👑":"crown","👓":"glasses","🕶":"sunglasses","👔":"formal","🩳":"shorts","👜":"bag","👛":"bag","🛍":"buy","🧳":"suitcase","💍":"ring","📿":"jewellery",
    "💄":"jewellery","🎀":"ribbon","🎗":"ribbon","🎁":"gift","🎈":"balloon","🎉":"celebrate","🎊":"celebrate","🎆":"fireworks","🎇":"fireworks","🎏":"festival",
    "🎎":"doll","🪆":"doll","🧸":"teddy","🪅":"celebrate","🏆":"trophy","🥇":"medal","🥈":"medal","🥉":"medal","🏅":"medal","🎖":"medal","🎫":"ticket","🎟":"ticket",
    "🎭":"stage","🎪":"festival","🎢":"themepark","🎡":"themepark","🎠":"themepark","🎳":"ball","🎾":"ball","⚽":"football","🏀":"ball","🏈":"ball","⚾":"ball",
    "🏐":"ball","🏉":"ball","🏓":"racket","🏸":"shuttlecock","🏏":"cricketbat","🏑":"stick","🏒":"stick","🥅":"goalposts","⛳":"flag","🥏":"ball","🥋":"uniform",
    "🎽":"tshirt","🏁":"finishline","🚩":"flag","🏳":"flag","🏴":"flag","⚑":"flag","🎸":"guitar","🎻":"violin","🎹":"piano","🥁":"drum","🎺":"trumpet",
    "🎷":"saxophone","🪕":"guitar","🪘":"drum","🔔":"bell","🛎":"bell","🔕":"mute","🛏":"bed","🛌":"bed","🛋":"sofa","🪑":"chair","🚪":"door","🪟":"window",
    "🪞":"mirror","🚿":"shower","🛁":"bath","🛀":"bath","🚽":"bathroom","🧺":"basket","🗑":"bin","♻":"recycle","🚰":"water","🏺":"artefact","⚱":"artefact",
    "🪦":"monument","🏠":"house","🏡":"house","🏘":"house","🏚":"house","🛖":"hut","🏢":"building","🏬":"shop","🏪":"shop","🏣":"envelope","🏤":"envelope",
    "🏥":"hospital","🏦":"bank","🏨":"hotel","🏩":"hotel","🏛":"museum","🏗":"construction","🏭":"factory","🏯":"pagoda","🏰":"palace","💒":"church","⛪":"church",
    "🕌":"mosque","🛕":"temple","⛩":"temple","🛐":"religion","🗼":"tower","🗽":"monument","⛲":"fountain","⛺":"tent","🏕":"campsite","🏟":"stadium","🛣":"road",
    "🛤":"railway","🚧":"roadworks","🚦":"trafficlight","🚥":"trafficlight","🚸":"pedestrian","⛽":"fuel","🅿":"park","🚗":"car","🚙":"car","🚕":"taxi","🏎":"car",
    "🚓":"police","🚨":"police","🚑":"ambulance","🚒":"fireengine","🚌":"bus","🚎":"bus","🚐":"bus","🚚":"truck","🚛":"truck","🚜":"tractor","🛺":"taxi",
    "🛵":"motorbike","🏍":"motorbike","🚲":"bike","🦽":"wheelchair","🦼":"wheelchair","♿":"wheelchair","🩼":"crutch","🚂":"steamengine","🚆":"train","🚄":"train",
    "🚅":"train","🚇":"underground","🚉":"station","🚊":"tram","🚋":"tram","🚝":"tram","🚞":"train","✈":"plane","🛫":"plane","🛬":"plane","🛩":"plane",
    "🚁":"helicopter","🪂":"skydiving","🚢":"ship","🛳":"ship","⛴":"ferry","🛥":"boat","🚤":"boat","⛵":"sailboat","🛶":"canoe","⚓":"anchor","🛟":"lifejacket",
    "🛗":"lift","🛂":"passport","🛄":"suitcase","🛃":"passport","🔴":"dotred","🔵":"dotblue","🟢":"dotgreen","🟡":"dotyellow","🟠":"dotorange","🟣":"dotpurple",
    "⚫":"dotblack","⚪":"dotwhite","🟤":"dotbrown","⭕":"ring","🔘":"dotwhite","🟦":"sqblue","🟥":"sqred","🟩":"sqgreen","🟨":"sqyellow","🟧":"sqorange",
    "🟪":"sqpurple","⬛":"sqblack","⬜":"sqwhite","🔲":"sqblack","🔳":"sqwhite","🔺":"trired","🔻":"trireddown","🔷":"diamondblue","🔶":"diamondorange","🔹":"diamondblue",
    "🔸":"diamondorange","💠":"diamond","🔁":"cyclearrows","🔄":"cyclearrows","🔃":"cyclearrows","🔀":"swap","➰":"rubberband","➿":"rubberband","🀄":"dragon","🃏":"games",
    "♟":"chessrook","⬆":"arrowup","⬇":"traydown","➡":"symarrow","⬅":"arrowleft","🔽":"arrowdown","🔼":"arrowup","⏫":"arrowup","🇨🇴":"flagcolombia",
    "🇮🇳":"flagindia","🇪🇸":"flagspain","🇦🇺":"flagaustralia","🇳🇿":"flagnewzealand","🇲🇦":"flagmorocco","🇨🇺":"flagcuba","🇨🇳":"flagchina","🇲🇾":"flagmalaysia",
    "🇲🇽":"flagmexico","🇨🇦":"flagcanada","🇹🇭":"flagthailand","🇵🇬":"flagpng","🛒":"trolley","🎚":"level","🛝":"slide","♨":"hotsprings","💥":"crash","👯":"dance",
    "🪥":"toothbrush","🎣":"fish","🙃":"happy","⛱":"umbrella","🛢":"oil","🛞":"wheel",
  };
  const T = {
    "abc":"letters","alert-triangle":"warning","angle":"angle","apple":"apple","arrow-down":"arrowdown","arrow-left":"arrowleft","arrow-right":"symarrow",
    "arrow-up":"arrowup","arrow-up-right":"chartup","arrows-exchange":"swap","arrows-move":"move","atom":"atom","atom-2":"atom","ban":"ban",
    "barbell":"strength","bell":"bell","body-scan":"body","bolt":"lightning","book":"book","book-2":"book","books":"books","bowl-spoon":"bowl","box":"box",
    "brain":"brain","bug":"bug","building-bank":"museum","bulb":"bulb","calculator":"calculator","cell":"cell","chart-bar":"data","chart-line":"chartup",
    "check":"symtick","chevron-down":"arrowdown","chevron-right":"symarrow","chevron-up":"arrowup","circle":"ring","circle-check":"symtick",
    "circuit-battery":"battery","circuit-bulb":"bulb","clock":"clock","cloud-rain":"rainy","compass":"compass","confetti":"celebrate","crown":"crown",
    "cube":"cube","device-gamepad-2":"videogame","dice":"dice","divide":"divide","dna-2":"dna","download":"traydown","droplet":"water",
    "droplet-half":"water","ear":"ears","equal":"equals","eye":"eyes","eye-off":"hide","file-text":"paper","fish":"fish","flag":"flag",
    "flag-3":"finishline","flame":"fire","flask":"testtube","flower":"flower","folders":"folder","gauge":"gauge","grain":"wheat",
    "hand-finger-right":"sympoint","headphones":"headphones","heart":"heart","heartbeat":"heartrate","help-circle":"symask","hierarchy-2":"foodchain",
    "home":"house","key":"key","list-numbers":"numbers","lock":"lock","lungs":"lungs","magnet":"magnet","mail":"envelope","math-function":"graph",
    "maximize":"fullscreen","menu-2":"menubars","message-circle":"talkbubble","microphone":"microphone","microscope":"microscope","mood-smile":"happy",
    "moon":"moon","moon-stars":"constellation","mountain":"mountain","music":"music","notebook":"notebook","notes":"symwrite","paw":"footprint",
    "pencil":"pencil","percentage":"percent","planet":"planet","plant-2":"potplant","player-pause":"sympause","player-play":"play","plug-connected":"plug",
    "presentation-analytics":"presentation","printer":"print","prism-light":"prism","puzzle":"puzzle","repeat":"cyclearrows","replace":"swap","rotate":"cyclearrows",
    "ruler-2":"ruler","ruler-measure":"ruler","salt":"salt","scale":"panbalance","school":"gradcap","search":"magnifier","seedling":"seedling","snail":"snail",
    "solar-panel":"solarpanel","sparkles":"sparkle","square":"sqwhite","square-dot":"sqblack","star":"star","stopwatch":"stopwatch","sun":"sun",
    "sun-wind":"sunny","target-arrow":"target","telescope":"telescope","temperature":"thermometer","temperature-plus":"thermometer",
    "temperature-sun":"heatwave","test-pipe":"testtube","topology-star-3":"network","trash":"bin","trees":"tree","trophy":"trophy","user":"silhouette",
    "volcano":"volcano","volume":"volume","wave-sine":"wave","weight":"weighscale","wind":"windy","world":"globe","x":"symcross",
    "arrow-right-circle":"symarrow","chevron-left":"arrowleft",
  };
  const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const keys = Object.keys(E).sort((a, b) => b.length - a.length);
  // an emoji, then its variation selector / skin tone / gender sign if any
  const RE = new RegExp('(' + keys.map(esc).join('|') + ')(?:\uFE0F|[\u{1F3FB}-\u{1F3FF}])*(?:\u200D[\u2640\u2642]\uFE0F?)?', 'gu');
  // arrows and marks are typography inside sentences and sums, but icons on buttons, chips and menus: drawn there only
  const U = { '→': 'symarrow', '←': 'arrowleft', '↑': 'arrowup', '↓': 'arrowdown', '✕': 'symcross', '☰': 'menubars', '▶': 'play', '◀': 'arrowleft', '⬇': 'traydown', '↻': 'cyclearrows', '↺': 'cyclearrows', '⛶': 'fullscreen' };
  const URE = /[→←↑↓✕☰▶◀⬇↻↺⛶]\uFE0F?/gu, UI = 'button,a.btn,.btn,.chip,.qkind,[role="button"],[role="tab"],nav,.tab,.pill';
  const name = e => E[e.replace(/\uFE0F/g, '')] || U[e.replace(/\uFE0F/g, '')] || null;
  const SAY = { cyclearrows: 'arrows in a circle', gradcap: 'graduation cap', magnifier: 'magnifying glass', hotdrink: 'hot drink', strawcup: 'cup with a straw', cricketbat: 'cricket bat', housefly: 'fly', computermouse: 'computer mouse', panbalance: 'balance', potplant: 'plant in a pot', sprig: 'plant', trireddown: 'red triangle', traydown: 'download' };
  const say = n => SAY[n] || n.replace(/^sym/, '').replace(/^flag(.+)/, 'flag of $1').replace(/^sq/, 'square ').replace(/^dot/, 'dot ').replace(/^(heart|diamond)(?!empty)(.+)/, '$2 $1');   // what a screen reader says
  const has = s => typeof s === 'string' && (RE.lastIndex = 0, RE.test(s));
  const hasU = s => typeof s === 'string' && (URE.lastIndex = 0, URE.test(s));
  const tpl = document.createElement('template');
  // a drawing as an element; still: no animation (interface icons and small pictures in sentences)
  function el(n, size, label, cls) {
    if (!window.Art || !Art.has(n)) return null;
    const h = Art.svg(n, 96, label || n);
    tpl.innerHTML = /#(?!222\b)[0-9a-f]{3,8}\b/i.test(h) ? h : h.replace(/#222\b/g, 'currentColor');   // a sign drawn in one dark colour (menu bars, arrows) takes the colour of its text: else it is lost in dark mode and on dark buttons
    const s = tpl.content.firstChild;
    s.setAttribute('width', size); s.setAttribute('height', size); s.classList.add('artstill'); if (n === 'symarrow' || n === 'arrowleft') s.classList.add('turns'); /* in Arabic it points the other way (styles.css) */ if (cls) cls.split(' ').forEach(c => c && s.classList.add(c));
    if (!label) { s.setAttribute('aria-hidden', 'true'); s.removeAttribute('aria-label'); s.removeAttribute('role'); }
    return s;
  }
  // AtomicIcons.ic(name, o) asks here first (tools/build-icons.mjs): the library drawing for the icon, or null for the Tabler one
  window.CamArtIcon = (n, o) => { o = o || {}; const a = T[n]; if (!a) return null;
    return el(a, o.size || '1.25em', o.label, 'ti-i ti-art' + (o.cls ? ' ' + o.cls : '')); };
  // text with emoji → [text, drawing, text…]
  function swap(s, re) {
    re = re || RE; const out = []; let last = 0, m; re.lastIndex = 0;
    while ((m = re.exec(s))) { const n = name(m[1] || m[0]); if (!n || !window.Art || !Art.has(n)) continue;
      if (m.index > last) out.push(document.createTextNode(s.slice(last, m.index)));
      const sp = document.createElement('span'); sp.className = 'artinl artemo'; sp.setAttribute('role', 'img'); sp.setAttribute('aria-label', say(n)); sp.append(el(n, '1.3em'));
      out.push(sp); last = m.index + m[0].length; }
    if (!out.length) return null;
    if (last < s.length) out.push(document.createTextNode(s.slice(last)));
    return out;
  }
  const SKIP = 'textarea,input,select,option,script,style,title,.capbar,[contenteditable="true"],.noart';
  const NS = 'http://www.w3.org/2000/svg';
  function fix(root) {
    if (!root || !window.Art) return;
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); const hits = [];
    for (let n = w.nextNode(); n; n = w.nextNode()) if ((has(n.nodeValue) || hasU(n.nodeValue) && n.parentNode && n.parentNode.closest && n.parentNode.closest(UI)) && n.parentNode && n.parentNode.closest && !n.parentNode.closest(SKIP)) hits.push(n);
    for (const n of hits) {
      const p = n.parentNode; if (!p) continue;
      if (p.namespaceURI === NS) {   // an emoji drawn in an SVG <text> (island map signs): put the drawing where the text stood
        const t = p.closest('text'); if (!t) continue; const only = n.nodeValue.replace(RE, '').trim() === '';
        RE.lastIndex = 0; const m = RE.exec(n.nodeValue); const a = m && name(m[1]); if (!a || !Art.has(a)) continue;
        const fs = parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize) || 16, x = parseFloat(t.getAttribute('x') || 0), y = parseFloat(t.getAttribute('y') || 0);
        const anchor = t.getAttribute('text-anchor') || getComputedStyle(t).textAnchor, sz = fs * 1.15;
        tpl.innerHTML = Art.svg(a, 96, a); const s = tpl.content.firstChild; s.classList.add('artstill');
        s.setAttribute('width', sz); s.setAttribute('height', sz); s.setAttribute('x', anchor === 'middle' ? x - sz / 2 : anchor === 'end' ? x - sz : x); s.setAttribute('y', y - sz * .85);
        if (only) t.replaceWith(s); else {   // emoji beside words ("★ 0/15", "Tap to listen 🔊"): the drawing goes next to the words, not over them
          const lead = m.index === 0; n.nodeValue = n.nodeValue.replace(RE, '').trim(); t.before(s);
          let len = 0; try { len = t.getComputedTextLength(); } catch (e) { } if (!len) len = n.nodeValue.length * fs * .55;
          const g = fs * .25, x0 = anchor === 'middle' ? x - len / 2 : anchor === 'end' ? x - len : x;   // where the words start
          if (lead) { s.setAttribute('x', x0 - sz - g); } else s.setAttribute('x', x0 + len + g);
          if (anchor !== 'end' && lead) { t.setAttribute('x', x + sz + g); s.setAttribute('x', x0); }   // start-anchored: move the words right of the drawing
          if (anchor === 'end' && !lead) { t.setAttribute('x', x - sz - g); s.setAttribute('x', x - sz); }   // end-anchored: keep the drawing at the edge
        }
        continue;
      }
      let parts = has(n.nodeValue) ? swap(n.nodeValue) : null;
      if (p.closest(UI)) { const src = parts || [n]; const out = []; for (const x of src) { if (x.nodeType === 3 && hasU(x.nodeValue)) out.push(...(swap(x.nodeValue, URE) || [x])); else out.push(x); } if (out.length !== src.length || parts) parts = out; }
      if (parts) n.replaceWith(...parts);
    }
  }
  const go = () => { fix(document.body); new MutationObserver(ms => ms.forEach(m => m.type === 'characterData' ? fix(m.target.parentNode) : m.addedNodes.forEach(x => x.nodeType === 1 ? fix(x) : x.nodeType === 3 && x.parentNode && fix(x.parentNode)))).observe(document.body, { childList: true, subtree: true, characterData: true }); };
  if (document.body) go(); else document.addEventListener('DOMContentLoaded', go);
  // a picture for code that draws (canvas): an Image of the drawing
  const IMG = {};
  function image(e) { const n = name(e) || e; if (IMG[n]) return IMG[n]; if (!window.Art || !Art.has(n)) return null;
    const i = new Image(); i.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(Art.svg(n, 96, n).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ')); return (IMG[n] = i); }
  const css = document.createElement('style');
  css.textContent = '.artstill,.artstill *{animation:none!important}.artemo{display:inline-block;line-height:0;vertical-align:-.28em}.artemo svg{overflow:visible}.ti-art{flex:none}';
  (document.head || document.documentElement).append(css);
  window.CamEmoji = { E, T, RE, name, has, swap, fix, el, image };
})();
