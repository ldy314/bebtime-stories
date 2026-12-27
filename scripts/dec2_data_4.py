# -*- coding: utf-8 -*-
# 12 月批次 4：12-26/27 科学补齐 + 12-28 ~ 12-31 全套（未来日期，自动化会跳过）
from dec2_data_1 import S

def S2(id_, date, ds, title, preview, moral, content, lang):
    return S(id_, date, ds, title, lang, preview, moral, content)

D4 = []

# ---------- 12-26 周六 ----------
D4.append(S('2026-12-26-science-cn', '2026年12月26日 · 星期六', '12/26',
    '🔬 糖放进温水里为什么不见了（0-1岁）', 'zh',
    '一勺糖放进温水里，搅一搅——咦，糖不见了！水却变甜了。糖躲到哪里去了？',
    '糖没有不见，它化成了一个个小到看不见的糖颗粒，钻进水颗粒中间「藏」了起来，这叫溶解。搅一搅，糖化得更快。盐也是这样化的哦。',
    ['宝宝帮妈妈搅糖水。','白白的糖，一勺，','「扑通」跳进温水里。','搅呀搅，搅呀搅，','咦——糖不见了！','可是抿一口，','甜甜的！','糖躲到哪里去了？','它没有躲，它「化」了：','糖变成了好多好多，','小到眼睛看不见的糖颗粒，','钻进水颗粒的中间，','你藏在我身边，','我藏在你身边，','均匀地散开。','这就叫溶解。','搅拌像在帮糖跑得更快，','搅一搅，化得快；','不搅，就要等一等。','水越暖，糖越容易化——','所以妈妈用温水。','盐水、糖水都一样，','化了的「宝贝」还在水里，','只是换了隐身衣。','喝一口糖水，','甜甜的，','那是糖在说：','「我在这儿呢！」'], sci=True))
D4.append(S('2026-12-26-science-en', 'December 26, 2026 · Saturday', '12/26',
    '🔬 Science Story (0-1 yr): Where Does the Sugar Go?', 'en',
    'A spoonful of sugar goes into warm water, stir, stir — hey, the sugar is gone! But the water tastes sweet. Where did the sugar hide?',
    'The sugar did not vanish — it broke into tiny bits too small to see, tucked in between the water particles. This is called dissolving. Stirring makes sugar dissolve faster. Salt dissolves the same way.',
    ['Baby helps Mommy stir sugar water.','A spoonful of white sugar,','"plop" into the warm water.','Stir, stir, stir —','huh, the sugar is gone!','But take a little sip —','so sweet!','Where did the sugar hide?','It did not hide — it dissolved:','the sugar became so many bits,','too small for eyes to see,','slipping in between the water bits,','each one tucked beside another,','spread out evenly.','This is called dissolving.','Stirring helps sugar run faster,','stir — it dissolves quickly;','without stirring, it just takes longer.','Warmer water dissolves sugar better —','that is why Mommy uses warm water.','Salt water, sugar water, all the same:','the dissolved "treasure" is still in the water,','just wearing an invisibility cloak.','One sip of sugar water,','sweet and gentle —','that is the sugar saying:','"I am right here!"'], sci=True))

# ---------- 12-27 周日 ----------
D4.append(S('2026-12-27-science-cn', '2026年12月27日 · 星期日', '12/27',
    '🔬 冬天太阳为什么斜斜的（0-1岁）', 'zh',
    '冬天的太阳，总是斜斜地挂在天上，影子拉得长长的。夏天的太阳可是站得高高的呀。太阳也会「换姿势」吗？',
    '冬天，太阳在天上走矮矮的斜路，光斜斜地照过来，又薄又软，不够热；影子也被拉得长长的。夏天太阳走高高的直路，光又直又猛，所以热。',
    ['冬天的下午，','宝宝和妈妈出门散步。','影子好长好长，','宝宝走，影子走，','宝宝像被拉长了一样！','抬头找太阳——','咦，太阳斜斜的，','挂在半空中，','不像夏天那样站得高高。','太阳换姿势了吗？','是的哦。','冬天的时候，','太阳在天上走的路矮矮的，','光斜斜地射下来，','穿过好长好长的冷空气，','路上「累」掉了一些热，','照到身上就软软的、薄薄的。','光斜，影子也斜，','所以影子被拉得长长的。','夏天就不一样啦，','太阳走高高的直路，','光直直地射下来，','又猛又热，','影子短短的，缩在脚边。','冬天斜斜的太阳，','虽然不热，','但照在雪地上亮晶晶的，','也很好看。'], sci=True))
D4.append(S('2026-12-27-science-en', 'December 27, 2026 · Sunday', '12/27',
    '🔬 Science Story (0-1 yr): Why the Winter Sun Hangs Low', 'en',
    'The winter sun always hangs slanting in the sky, and shadows stretch out long. In summer the sun stood high up. Does the sun change its posture?',
    'In winter the sun travels a low, slanted path; its rays come in thinly and softly, losing heat along the long way through cold air. Shadows stretch long. In summer the sun takes a high, straight path — direct and strong.',
    ['A winter afternoon,','baby and Mommy out for a walk.','The shadow is so long,','baby walks, shadow walks,','baby looks stretched like taffy!','Look up for the sun —','huh, the sun hangs slanting,','halfway down the sky,','not standing high like in summer.','Did the sun change its posture?','It did!','In winter,','the sun walks a low path across the sky,','rays slanting down,','traveling through a long stretch of cold air,','losing some heat on the way,','so it feels soft and thin on our skin.','Slanted light means slanted shadows,','so shadows stretch out long.','Summer is different:','the sun walks a high straight path,','rays shoot straight down,','strong and hot,','shadows short, tucked at our feet.','The slanting winter sun,','though not hot,','makes the snowy ground sparkle —','also very pretty.'], sci=True))

# ---------- 12-28 周一 ----------
D4.append(S('2026-12-28-cn', '2026年12月28日 · 星期一', '12/28',
    '小手套找朋友（0-1岁）', 'zh',
    '一只红手套躺在门口，孤零零的：我的朋友去哪儿了？找呀找——原来另一只躲在沙发底下！两只手套碰碰头，暖乎乎地抱在一起。',
    '好朋友走散了不要慌，慢慢找一定会找到。两只手套在一起，手手才暖和；好朋友在一起，心里才暖和。',
    ['早晨，要出门啦。','妈妈拿围巾，爸爸穿棉衣。','咦——门口的鞋垫上，','躺着一只红手套。','另一只呢？','红手套心里想：','我的朋友去哪儿了？','它有点着急，','（好啦好啦，是宝宝替它着急。）','宝宝东看看：','没有。','西看看：','也没有。','红手套躲在门后看：','没有。','椅子下面？','只有一颗小纽扣。','宝宝爬到沙发边，','小手伸进沙发底下——','「咻」！','拽出来一只皱巴巴的、','灰扑扑的手套！','不是不是，这是爸爸的。','再找——','床底下！','小毯子后面，','露出一点红色！','拉出来一看：','正是另一只红手套！','两只手套碰碰头，','靠在一起，','暖乎乎的。','宝宝的小手伸进去，','一只手一只，','五根手指排排队。','出门喽！','雪地里，','两只手套一前一后，','再也没有分开过。']))
D4.append(S('2026-12-28-en', 'December 28, 2026 · Monday', '12/28',
    'The Little Mitten Looks for Its Friend (0-1 yr)', 'en',
    'A red mitten lies by the door, all alone: where did my friend go? Look here, look there — the other one is hiding under the sofa! The two mittens bump heads and snuggle up warm.',
    'When friends get separated, don\'t panic — keep looking and you will find them. Two mittens together keep hands warm; two friends together keep hearts warm.',
    ['Morning — time to go out!','Mommy grabs the scarf, Daddy puts on the coat.','Huh — on the doormat,','lies one red mitten.','Where is the other one?','The red mitten wonders:','where did my friend go?','It feels a little worried.','Baby looks left:','not there.','Baby looks right:','not there either.','Behind the door?','Nope.','Under the chair?','Only a little button.','Baby crawls to the sofa,','reaches a small hand underneath —','"whoosh!"','Pulls out a wrinkly,','dusty glove!','No, no — that is Daddy\'s.','Look again —','under the bed!','Behind the little blanket,','a bit of red peeks out!','Pull it out and look:','it is the other red mitten!','The two mittens bump heads,','lean together,','snug and warm.','Baby\'s little hands slip in,','one hand each,','five fingers in a row.','Out the door!','In the snow,','the two mittens front and back,','never apart again.']))
D4.append(S('2026-12-28-science-cn', '2026年12月28日 · 星期一', '12/28',
    '🔬 冷的时候为什么会发抖（0-1岁）', 'zh',
    '天气好冷呀，宝宝的小身子突然自己抖起来：哒哒哒、哒哒哒，牙齿也轻轻打架。这是谁在动？',
    '发抖是身体在给自己「生火取暖」：肌肉快速地缩了又放、放了又缩，会产生热量，帮身体升温。牙齿打架也是一样的道理。',
    ['外面好冷呀，','呼——呼——','北风像大口大口吹气。','宝宝的小身子，','忽然自己抖起来：','哒哒哒，哒哒哒，','肩膀一耸一耸，','牙齿轻轻打架，','「得得得」。','是宝宝自己想抖的吗？','是身体在帮忙呢！','身体里有一件「隐形棉衣」，','太冷的时候，','它就摇铃铛：','「该生火啦！该生火啦！」','肌肉收到命令，','快速地缩——放——缩——放，','像在原地小跑步，','一动就产生热量，','热量一点点，','身体就慢慢暖回来。','牙齿「打架」也是一样，','咬肌在运动，','也在小小地生火。','所以发抖不可怕，','那是身体在说：','「我在给你加衣服的热呢，','快回家暖和暖和吧！」'], sci=True))
D4.append(S('2026-12-28-science-en', 'December 28, 2026 · Monday', '12/28',
    '🔬 Science Story (0-1 yr): Why We Shiver When Cold', 'en',
    'It is so cold outside — baby\'s little body suddenly shivers all by itself: brrr, brrr, and the teeth gently chatter. Who is moving?',
    'Shivering is the body making its own heat: muscles quickly tighten and relax, again and again, producing warmth. Chattering teeth work the same way.',
    ['Outside it is so cold,','whoo — whoo —','the north wind blows big gusts.','Baby\'s little body,','suddenly shivers by itself:','brrr, brrr,','shoulders hunching up,','teeth gently chattering,','"t-t-t".','Did baby decide to shiver?','No — the body is helping!','Inside the body there is an "invisible coat",','and when it is too cold,','it rings the bell:','"Time to make heat! Time to make heat!"','The muscles get the order,','tighten — relax — tighten — relax,','fast, like running in place,','and movement makes heat,','a little at a time,','the body warms back up.','Chattering teeth are the same,','the jaw muscles exercising,','making a little fire too.','So shivering is not scary —','the body is saying:','"I am making warmth for you,','let\'s go home and get cozy!"'], sci=True))

# ---------- 12-29 周二 ----------
D4.append(S('2026-12-29-cn', '2026年12月29日 · 星期二', '12/29',
    '窗台上的小麻雀（0-1岁）', 'zh',
    '一只小麻雀落在窗台上，蓬成一个圆滚滚的小毛球，蹦一下，啄一啄，歪头看看宝宝。隔着玻璃，宝宝和麻雀互相打了招呼。',
    '小麻雀冬天会把羽毛蓬起来，藏在羽毛里的小空气帮它保暖。宝宝用眼睛轻轻看、不用手拍玻璃，就是对小麻雀最好的招呼。',
    ['冬天的早晨，','宝宝正在喝奶，','「噗」——','窗台上落了个小东西！','圆滚滚的，','棕棕灰灰的，','像一颗会蹦的小毛球。','是小麻雀！','它蹦一下，','停一停；','再蹦一下，','歪着小脑袋，','隔着玻璃看宝宝。','宝宝也看它，','两个人（猫？鸟？娃娃？）','互相打量。','小麻雀把羽毛，','蓬得鼓鼓的，','像给自己吹了个气球。','为什么蓬成球呀？','蓬起来的羽毛里，','藏着好多小空气，','小空气暖暖的，','像穿了羽绒服。','它啄啄窗台，','找到一小粒面包屑——','妈妈昨天撒的！','「笃笃笃」，吃得真香。','宝宝悄悄伸出小手，','隔空虚虚地摸了摸，','没有拍玻璃，没有大声喊。','小麻雀吃饱了，','蹦到窗台边上，','又回头看了宝宝一眼，','「噗」地飞走了，','翅膀扇过的地方，','落下两根小绒毛，','轻轻打着旋。']))
D4.append(S('2026-12-29-en', 'December 29, 2026 · Tuesday', '12/29',
    'The Little Sparrow on the Windowsill (0-1 yr)', 'en',
    'A little sparrow lands on the windowsill, puffed into a round fluffy ball. Hop, peck, tilt its head — it looks at baby through the glass. Baby and sparrow say hello to each other.',
    'In winter sparrows fluff up their feathers; the air trapped inside keeps them warm. Watching gently without tapping the glass is the best hello for a little sparrow.',
    ['A winter morning,','baby is drinking milk,','"puff" —','something small lands on the windowsill!','Round and chubby,','brown and gray,','like a hopping fluffy ball.','A little sparrow!','It hops once,','pauses;','hops again,','tilts its little head,','looking at baby through the glass.','Baby looks back,','the two of them','sizing each other up.','The sparrow puffs its feathers,','round and round,','like blowing up a balloon.','Why puff into a ball?','In the fluffed feathers,','lots of little air hides,','little air is warm,','like wearing a down jacket.','It pecks the windowsill,','finds a little crumb of bread —','Mommy sprinkled it yesterday!','"tap tap tap", yum yum yum.','Baby quietly reaches out a small hand,','patting the empty air gently,','no tapping the glass, no shouting.','Full and happy,','the sparrow hops to the edge,','glances back at baby once,','"puff" — away it flies,','and where its wings passed,','two little down feathers fall,','spinning slowly.']))
D4.append(S('2026-12-29-science-cn', '2026年12月29日 · 星期二', '12/29',
    '🔬 小鸟冬天为什么羽毛蓬蓬的（0-1岁）', 'zh',
    '冬天的小鸟，圆得像个小毛球，走两步都要滚一圈的样子。它长胖了吗？没有——它只是把羽毛「撑」开了！',
    '小鸟蓬起羽毛，羽毛之间会藏进许多小空气。空气不容易传热，就像给小鸟裹了一层看不见的羽绒服，暖乎乎地过冬。',
    ['冬天的树枝上，','一只小麻雀站在那里，','圆滚滚，胖乎乎，','像个会眨眼的小毛球。','咦，夏天的时候，','它还是扁扁的呀，','是不是冬天吃太胖了？','才不是呢！','它只是把羽毛，','一根一根「撑」开了，','像撑开一把小伞。','羽毛一蓬，','羽毛和小羽毛之间，','就藏进了好多小空气。','小空气有个本事：','不爱传热，','热的跑不出去，','冷的钻不进来。','等于给小鸟裹了，','一层看不见的羽绒服！','所以冬天的小鸟，','都爱蓬成球：','站在枝头蓬一蓬，','晒太阳蓬一蓬，','风来了更要蓬一蓬。','我们冬天穿羽绒服，','暖的也是里面的小空气——','小鸟早就知道这个秘密啦，','自己的羽毛就是自己的羽绒服。'], sci=True))
D4.append(S('2026-12-29-science-en', 'December 29, 2026 · Tuesday', '12/29',
    '🔬 Science Story (0-1 yr): Why Birds Look Puffy in Winter', 'en',
    'A winter bird looks round like a little fluffy ball, ready to roll with every step. Did it get fat? No — it just "puffed up" its feathers!',
    'When a bird fluffs up, lots of little air hides between the feathers. Air does not pass heat easily, so it works like an invisible down jacket, keeping the bird warm all winter.',
    ['On a winter branch,','a little sparrow stands,','round and chubby,','like a blinking fluffy ball.','But in summer,','it looked flat and slim —','did it overeat in winter?','Not at all!','It only puffed up its feathers,','one by one,','like opening a little umbrella.','Once fluffed,','between the feathers,','lots of little air hides away.','Little air has a talent:','it does not like passing heat —','warmth cannot escape,','cold cannot sneak in.','Like wrapping the bird in','an invisible down jacket!','So winter birds love puffing into balls:','puffing on the branch,','puffing in the sunshine,','puffing even more when wind blows.','Our down jackets are warm','because of the air inside too —','the birds knew this secret long ago:','their feathers are their own down jackets.'], sci=True))

# ---------- 12-30 周三 ----------
D4.append(S('2026-12-30-cn', '2026年12月30日 · 星期三', '12/30',
    '日历的最后几页（0-1岁）', 'zh',
    '墙上的日历厚厚的，一年里被翻掉好多页，只剩薄薄几页了。爸爸把宝宝抱到日历前，一页一页往回翻——哇，每一页里都藏着一件小事。',
    '时间像日历一样，一页一页轻轻走过。翻过去的日子没有丢，它们变成了「做过的事」「笑过的声」，好好收在心里。明天，又是新的一页。',
    ['傍晚，暖黄的灯。','爸爸抱起宝宝，','走到墙边的日历前。','日历薄薄的啦——','厚厚的一本，','只剩下最后几页。','爸爸说：这一年，','快讲完喽。','宝宝的小手抓住日历，','爸爸扶着小手，','轻轻往回翻一页——','「七月」，','那页下面写着：','第一次去公园，','看了大白鹅。','再翻一页——','「九月」，','写着：','家里多了一个小娃娃！','再翻——','「十一月」，','写着：','小娃娃会抓铃铛了，','叮铃铃，笑得咯咯的。','宝宝「哇」了一声，','小手拍日历，','啪嗒，啪嗒。','翻回今天这页，','「十二月」，','只剩薄薄几页了。','爸爸说：翻过去的日子，','没有丢哦。','它们变成了，','去过的公园、笑出的声音，','收在我们心里，','天天陪着长大。','明天，日历翻开新的一页，','又是全新的一天。','宝宝趴在爸爸肩头，','看着日历，','慢慢闭上眼睛，','睡了。']))
D4.append(S('2026-12-30-en', 'December 30, 2026 · Wednesday', '12/30',
    'The Last Pages of the Calendar (0-1 yr)', 'en',
    'The wall calendar was thick, but a year of pages has been turned away — only a few left. Daddy holds baby up to the calendar and flips back, page by page — wow, every page hides a little story.',
    'Time walks by gently, page by page, like a calendar. The turned pages are not lost — they become "things we did" and "sounds of laughter", kept safely in our hearts. Tomorrow is a brand-new page.',
    ['Evening, warm yellow light.','Daddy lifts baby up,','walks to the wall calendar.','The calendar is thin now —','once so thick,','only the last few pages left.','Daddy says: this year,','is almost finished.','Baby\'s little hand grabs the calendar,','Daddy steadies the small hand,','gently flips back one page —','"July",','and under it is written:','first trip to the park,','watched the big white geese.','Flip again —','"September",','it says:','our family has a new little baby!','Flip again —','"November",','it says:','the baby can grab a bell now,','ding-ling-ling, giggling.','Baby goes "wow",','patting the calendar,','tap, tap.','Flip to today\'s page,','"December",','only a few thin pages left.','Daddy says: the turned pages','are not lost.','They became','the park we visited, the sounds we laughed,','kept in our hearts,','growing with us every day.','Tomorrow the calendar opens a new page,','a brand-new day.','Baby rests on Daddy\'s shoulder,','looking at the calendar,','slowly closing little eyes,','falling asleep.']))
D4.append(S('2026-12-30-science-cn', '2026年12月30日 · 星期三', '12/30',
    '🔬 日历为什么要一页一页翻（0-1岁）', 'zh',
    '日历一天一张，撕一张，就过去一天。为什么一天要分成一小页一小页，不做成一大张呢？',
    '时间是从前到后、一小步一小步走的。把一天做成一页，撕一页就知道过了一天，看得见、摸得着，帮助我们记日子。地球转一圈是一天，月亮圆缺一轮是一月，绕太阳一圈是一年。',
    ['墙上的日历，','厚厚一沓。','今天过完，','「嘶啦」撕下一张；','明天过完，','再撕一张。','撕到最后薄薄的，','一年就过完啦。','为什么一天一页呢？','因为时间呀，','是一小步一小步走的：','地球自己转一圈，','就是一天，','白天加黑夜；','月亮圆圆缺缺变一轮，','差不多一个月；','地球绕着太阳跑一大圈，','就是一年。','一天一小页，','就像给时间，','拍了好多小照片。','撕一页，看一页，','哪天去了公园，','哪天落了第一场雪，','翻回去都找得到。','要是做成一大张，','日子混在一起，','就数不清啦。','明天撕下最后一页，','日历就换新的了——','时间不慌不忙，','一天一天，','陪着我们长大。'], sci=True))
D4.append(S('2026-12-30-science-en', 'December 30, 2026 · Wednesday', '12/30',
    '🔬 Science Story (0-1 yr): Why Calendars Turn Page by Page', 'en',
    'One calendar page a day; tear one off and a day has passed. Why divide days into small pages instead of one big sheet?',
    'Time walks forward in small steps. One page per day makes time visible and countable. The Earth spins once for a day; the moon\'s round of phases makes a month; one big trip around the Sun makes a year.',
    ['The calendar on the wall,','a thick stack.','When today is over,','"rip" — one page off;','when tomorrow is over,','another page off.','Tear down to the last thin pages,','and the year is done!','Why one page a day?','Because time','walks in little steps:','the Earth spins around once,','that is one day —','daytime plus night;','the moon rounds through its phases once,','about one month;','the Earth makes one big circle around the Sun,','that is one year.','One day, one small page,','is like taking lots of little photos of time.','Tear a page, see a page —','which day we went to the park,','which day the first snow fell,','flip back and you can find it.','If it were one big sheet,','all the days would mix together,','impossible to count.','Tomorrow the last page comes off,','and the calendar gets a new one —','time is never in a hurry,','one day at a time,','growing up with us.'], sci=True))

# ---------- 12-31 周四 ----------
D4.append(S('2026-12-31-cn', '2026年12月31日 · 星期四', '12/31',
    '晚安，2026（0-1岁）', 'zh',
    '今天是今年的最后一天。窗外远处的钟楼要敲新年钟声，家里的灯暖暖的。宝宝洗完澡，妈妈哼着歌，等着钟声「咚——」地传来。2026，晚安；2027，你好呀。',
    '一年的最后一天，和每一天一样：吃饱、洗澡、听歌、睡觉。好好睡这一觉，醒来就是新的一年——新的一天，慢慢长大。',
    ['十二月的最后一天，','天黑得早，','家里的灯早早亮了。','日历只剩一张，','妈妈说：今天是今年，','最后一天啦。','宝宝洗了个热热的澡，','香香的，软软的，','被裹进大毛巾里，','像一个小粽子。','喂饱饱，拍拍嗝，','妈妈抱着宝宝，','坐到窗边的小椅子上。','窗外远处，钟楼的尖尖顶，','亮着小小的灯。','爸爸说：等一会儿，','钟楼会敲新年的钟，','咚——咚——咚——','一年的尾巴上，','最响的十二声。','宝宝等着等着，','眼皮开始打架……','「咚——」','第一声钟传来，','低低的，远远的，','像大钟在说晚安。','第二声，第三声……','宝宝没数完，','就在妈妈的歌里睡着了。','妈妈轻轻把宝宝，','放进小床，','掖好被角。','窗外钟声还在敲，','暖暖的家里，','宝宝睡得香香的。','晚安，2026。','你好呀，2027——','我们明年见，','明年宝宝又长大一点点。']))
D4.append(S('2026-12-31-en', 'December 31, 2026 · Thursday', '12/31',
    'Goodnight, 2026 (0-1 yr)', 'en',
    'Today is the last day of the year. Far away, the clock tower will ring the New Year bell; the lamps at home glow warm. Baby has had a bath, Mommy hums a song, and together they wait for the "dong —" of the bell. Goodnight, 2026; hello, 2027.',
    'The last day of the year is like every day: eat well, bathe, listen to songs, sleep. Sleep this night well, and wake to a brand-new year — a new day, growing slowly.',
    ['The last day of December,','the sky darkens early,','the lamps at home light up early too.','One page left on the calendar,','Mommy says: today is the year\'s,','very last day.','Baby had a warm bath,','fragrant and soft,','wrapped in the big towel,','like a little rice dumpling.','Fed and full, tiny burps patted,','Mommy carries baby,','sitting on the little chair by the window.','Far outside, the clock tower\'s pointed top,','a small light glowing.','Daddy says: in a little while,','the tower will ring the New Year bell,','dong — dong — dong —','on the year\'s last tail,','the loudest twelve rings.','Baby waits and waits,','eyelids start to battle...','"Dong —"','the first ring arrives,','deep and far,','like a big bell saying goodnight.','The second ring, the third...','Baby never finishes counting,','falling asleep inside Mommy\'s song.','Mommy gently lays baby','into the little bed,','tucks the blanket corner.','Outside, the bell keeps ringing,','inside the warm home,','baby sleeps so sweetly.','Goodnight, 2026.','Hello, 2027 —','see you next year,','next year baby grows a little bit more.']))
D4.append(S('2026-12-31-science-cn', '2026年12月31日 · 星期四', '12/31',
    '🔬 烟花为什么五颜六色（0-1岁）', 'zh',
    '新年夜的天上，烟花「嘭」地开出一朵大金花，又「嘭」地开出一朵绿花、一朵红花。烟花哪里来的这么多颜色？',
    '烟花里装着不同的「彩色粉末」，每一种烧起来颜色不一样：有的烧出来红，有的绿，有的金。药被点燃、冲上天、炸开，彩色粉末一起烧，天上就开出五颜六色的大花。烟花要在很远的地方看，由大人放，宝宝只远看哦。',
    ['新年的晚上，','「嘭——」','天上开出一朵大金花！','「嘭——」','又是一朵，绿的！','再一朵，红的！','五颜六色，一朵接一朵，','像天空在放花。','烟花的颜色，','是哪里来的呀？','烟花的肚子里，','装着不同的「彩色粉末」：','有一种烧出来红红的，','有一种烧出来绿绿的，','还有一种，','烧出来金金亮亮的。','点火的叔叔一按，','药「嗖」地冲上天，','「嘭！」炸开，','彩色粉末一起烧起来，','就开出一朵大彩花。','为什么先看到花，','过一会儿才听到「嘭」？','因为光跑得飞快，','声音慢吞吞——','眼睛先看见，耳朵后听见。','看烟花要站得远远的，','由大人来放；','宝宝坐在妈妈怀里，','仰着头看：','哇——哇——','新年的天空，','开出一片会落下的星星。'], sci=True))
D4.append(S('2026-12-31-science-en', 'December 31, 2026 · Thursday', '12/31',
    '🔬 Science Story (0-1 yr): Why Fireworks Have So Many Colors', 'en',
    'On New Year\'s night, a firework "booms" into a big golden flower, then a green one, then a red one. Where do fireworks get so many colors?',
    'Fireworks carry different "color powders"; each burns a different color: some red, some green, some gold. Lit and launched, they burst high up, burning together into big colorful flowers. Only adults may set fireworks; baby watches from far away.',
    ['On New Year\'s night,','"boom —"','a big golden flower blooms in the sky!','"Boom —"','another one, green!','Another, red!','Color after color, flower after flower,','like the sky setting off blossoms.','Where do fireworks','get their colors?','Inside a firework\'s belly,','different "color powders" hide:','one kind burns red,','one kind burns green,','and another kind,','burns shiny gold.','The grown-up presses the switch,','the charge "whooshes" up high,','"boom!" it bursts,','the color powders burn together,','blooming into a big flower.','Why do we see the flower first,','and hear the "boom" later?','Because light runs so fast,','sound is slow and steady —','eyes see first, ears hear after.','Watch fireworks from far, far away,','only grown-ups may light them;','baby sits in Mommy\'s arms,','looking up:','wow — wow —','the New Year\'s sky,','blooming with falling stars.'], sci=True))
