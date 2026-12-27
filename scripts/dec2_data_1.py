# -*- coding: utf-8 -*-
# 12 月科学补齐批次 1：12-01 ~ 12-07（自动化只出了日常，科学缺）
D1 = []

def S(id_, date, ds, title, lang, preview, moral, content, sci=False):
    d = {'id': id_, 'date': date, 'dateShort': ds, 'title': title, 'language': lang,
         'ageGroup': '0-1', 'ageLabel': '0-1岁', 'preview': preview, 'moral': moral,
         'content': content, 'category': 'science' if sci else 'regular'}
    if sci:
        d['series'] = 'science'; d['seriesTitle'] = '科学故事'
        d['source'] = 'Children science common sense' if lang == 'en' else '儿童科普常识'
    return d

# ---------- 12-01 周二 ----------
D1.append(S('2026-12-01-science-cn', '2026年12月1日 · 星期二', '12/01',
    '🔬 雪是从云里落下来的（0-1岁）', 'zh',
    '天上白白的雪，是从哪里来的呀？抬头看，雪花从云朵里轻轻飘下来，一朵，又一朵，像天上的小羽毛。',
    '雪是云里的小水珠冻成的小冰晶。云里够冷的时候，小冰晶越长越大，最后轻轻飘落下来，就成了雪。',
    ['天空灰灰的，云朵低低的。','宝宝看窗外——','一朵小雪花飘下来啦！','雪是从哪里来的呀？','从天上的云里来的！','云里住着好多小水珠。','天一冷，小水珠打了个哆嗦，','变成了小小的冰晶。','冰晶们手拉手，','你贴我，我贴你，','越长越大，越长越胖。','云朵托不住啦，','它们就轻轻飘下来。','一朵，两朵，三朵……','像天上落下的小羽毛。','落在屋顶上，落在树枝上，','落在大地的怀抱里。','原来雪是云朵的礼物呀。'], sci=True))
D1.append(S('2026-12-01-science-en', 'December 1, 2026 · Tuesday', '12/01',
    '🔬 Science Story (0-1 yr): Snow Falls from Clouds', 'en',
    'Where does the white snow come from? Look up — snowflakes drift down from the clouds, one, and another, like tiny feathers from the sky.',
    'Snow is made of tiny droplets in clouds that freeze into little ice crystals. When it is cold enough, the crystals grow bigger and gently fall as snow.',
    ['The sky is gray, the clouds hang low.','Baby looks out the window —','a little snowflake floats down!','Where does snow come from?','It comes from the clouds up high!','Clouds hold many tiny droplets.','When it gets cold, each droplet shivers,','and turns into a tiny ice crystal.','The crystals hold hands,','sticking together,','growing bigger and bigger.','The cloud cannot hold them anymore,','so down they drift, so gently.','One, two, three...','Like little feathers from the sky.','On rooftops, on tree branches,','into the arms of the earth.','Snow is a gift from the clouds!'], sci=True))

# ---------- 12-02 周三 ----------
D1.append(S('2026-12-02-science-cn', '2026年12月2日 · 星期三', '12/02',
    '🔬 水遇冷会结冰（0-1岁）', 'zh',
    '小水洼一夜之间不见了，变成了一面亮亮的、滑滑的小镜子！摸一摸——凉凉的，硬硬的。原来水遇冷会结冰。',
    '水到了很冷很冷的时候（0摄氏度以下），会慢慢变成硬硬的冰。天一暖，冰又会化回水。水会变魔术呀。',
    ['早晨，宝宝到窗边看。','昨天的小水洼不见了！','变成一面亮亮的小镜子。','妈妈说：这叫冰。','宝宝伸出小手指，','轻轻摸一摸——','凉凉的，滑滑的，硬硬的。','水宝宝最怕冷。','天太冷的时候，','水宝宝们抱得紧紧的，','一动也不动了，','就变成了冰。','太阳出来，天变暖，','冰宝宝又慢慢松开手，','化回了软软的水。','结冰，化水，再结冰……','水最喜欢玩这个魔术啦。'], sci=True))
D1.append(S('2026-12-02-science-en', 'December 2, 2026 · Wednesday', '12/02',
    '🔬 Science Story (0-1 yr): Water Turns to Ice', 'en',
    'The little puddle vanished overnight — now it is a shiny, slippery little mirror! Touch it: cool, smooth, hard. Water turns to ice when it is very cold.',
    'When water gets very cold (below zero degrees), it slowly becomes hard ice. When it warms up, the ice melts back into water. Water does magic!',
    ['Morning — baby looks by the window.','Yesterday\'s little puddle is gone!','Now it is a shiny little mirror.','Mommy says: that is ice.','Baby reaches out one small finger,','touches it gently —','cool, smooth, and hard.','Little Water is afraid of the cold.','When the weather turns freezing,','the water droplets hug each other tight,','and stop moving altogether —','they become ice!','When the sun comes out and warms up,','the ice slowly lets go,','and melts back to soft water.','Freeze, melt, freeze again...','Water loves playing this magic trick!'], sci=True))

# ---------- 12-03 周四 ----------
D1.append(S('2026-12-03-science-cn', '2026年12月3日 · 星期四', '12/03',
    '🔬 冬天的树叶去哪儿了（0-1岁）', 'zh',
    '秋天的树上挂满了叶子，冬天一看——光秃秃的！叶子去哪儿了？别担心，它们只是回家休息啦。',
    '冬天冷、太阳少，大树就让叶子落下来，省水省力气，好好睡一觉。叶子落在泥土里，慢慢变成养分，继续照顾大树。',
    ['秋天，树上满满都是叶子。','冬天到了，再看一看——','咦，光秃秃的！','叶子去哪儿了呀？','原来，冬天又冷又干，','大树的「水」不够分了。','大树轻轻说：叶子们，','你们先下来休息吧。','叶子们就一片一片，','打着旋儿飘下来。','有的落在树脚下，','有的被风送到远处。','落叶钻进泥土里，','慢慢变成香香的养分。','春天一到，','大树喝饱了养分，','就长出新的小嫩芽！','叶子没有不见，','它们只是换了一种方式，','继续照顾大树呀。'], sci=True))
D1.append(S('2026-12-03-science-en', 'December 3, 2026 · Thursday', '12/03',
    '🔬 Science Story (0-1 yr): Where Do Winter Leaves Go?', 'en',
    'In autumn the tree was full of leaves. Now in winter — bare branches! Where did the leaves go? Don\'t worry, they just went home to rest.',
    'Winter is cold and dry, so the tree lets its leaves fall to save water and energy. The fallen leaves turn into nutrients in the soil and keep caring for the tree.',
    ['In autumn, the tree was full of leaves.','Winter comes — look again —','hey, the branches are bare!','Where did all the leaves go?','Well, winter is cold and dry,','the tree\'s water is not enough to share.','The tree whispers softly: leaves,','please come down and rest.','So the leaves drift down,','one by one, twirling in the air.','Some land at the tree\'s feet,','some the wind carries far away.','The fallen leaves slip into the soil,','slowly turning into sweet nutrients.','When spring arrives,','the tree drinks up the goodness,','and grows brand-new little buds!','The leaves are not gone —','they just found another way,','to keep caring for their tree.'], sci=True))

# ---------- 12-04 周五 ----------
D1.append(S('2026-12-04-science-cn', '2026年12月4日 · 星期五', '12/04',
    '🔬 汽车屁股为什么冒白气（0-1岁）', 'zh',
    '冬天的街上，汽车屁股后面总跟着一截白白的「小尾巴」，飘一飘就没了。那不是烟，是水变的气！',
    '汽车烧油会排出水蒸气，热的水蒸气一碰到冬天冷的空气，就凝成许许多多小水珠，看起来就是白白的「气」。哈白气也是一样的道理。',
    ['宝宝坐在车里看窗外。','前面一辆汽车，','屁股后面拖着白白的气，','像一条小尾巴。','宝宝咦了一声。','妈妈说：那不是烟哦。','汽车喝下油，发动起来，','会呼出热热的水蒸气。','冬天的空气冷冰冰，','热气一钻进去，','「变！」','凝成了千万颗小水珠。','小水珠聚在一起，','白白软软的，','就是我们看到的白气。','飘呀飘，散呀散，','一会儿就不见了。','宝宝冬天呼白气，','和汽车冒白气，','是一对好兄弟呢！'], sci=True))
D1.append(S('2026-12-04-science-en', 'December 4, 2026 · Friday', '12/04',
    '🔬 Science Story (0-1 yr): Why Cars Puff White Puffs', 'en',
    'On winter streets, a little white "tail" follows every car, then fades away. It is not smoke — it is water turned into vapor!',
    'Cars make hot water vapor. When the hot vapor meets cold winter air, it turns into millions of tiny droplets — that is the white "puff". Same reason our breath is white in winter.',
    ['Baby sits in the car, looking out.','The car ahead,','trails a white puff behind it,','like a little tail.','Baby goes "huh?"','Mommy says: that is not smoke.','The car burns fuel and runs,','and breathes out hot water vapor.','Winter air is icy cold —','when the hot vapor dives in,','"poof!"','It turns into millions of tiny droplets.','The droplets gather together,','white and soft —','that is the puff we see.','It drifts, it scatters,','and soon fades away.','Baby\'s white breath in winter,','and the car\'s white puff —','they are little twins!'], sci=True))

# ---------- 12-05 周六 ----------
D1.append(S('2026-12-05-science-cn', '2026年12月5日 · 星期六', '12/05',
    '🔬 熊为什么要冬眠（0-1岁）', 'zh',
    '冬天到了，森林里静悄悄的。大熊呢？它在树洞里，呼噜呼噜睡大觉呢——这一睡，要睡整整一个冬天！',
    '冬天又冷又难找到吃的。熊秋天吃得多多的，把营养存在身体里，然后钻进洞里睡大觉，靠身体里存着的营养慢慢过冬，这就叫冬眠。',
    ['冬天的森林，静悄悄。','小河不唱歌了，叶子落光了。','大熊呢？大熊去哪儿了？','嘘——','在树洞里呢！','大熊卷成一个大圆球，','呼噜——呼噜——','睡得可香啦。','为什么要睡一整个冬天呀？','冬天太冷了，','果子没有了，鱼躲起来了，','找不到什么吃的。','可是大熊聪明——','秋天的时候，它吃了好多好多，','把营养存在身体里，','像背了一个大大的粮袋。','然后钻进洞，闭上眼睛，','靠粮袋里的营养，','慢慢慢慢过冬。','春天花一开，','大熊伸个大懒腰，','揉揉眼睛出来啦！','这一觉，叫冬眠。'], sci=True))
D1.append(S('2026-12-05-science-en', 'December 5, 2026 · Saturday', '12/05',
    '🔬 Science Story (0-1 yr): Why Bears Sleep All Winter', 'en',
    'Winter is here and the forest is quiet. Where is the big bear? In a tree cave, snoring away — a sleep that lasts the whole winter!',
    'Winter is cold and food is hard to find. The bear eats a lot in autumn, stores nutrition in its body, then sleeps in a cave through winter. This is called hibernation.',
    ['The winter forest is so quiet.','The river stops singing, the leaves are all gone.','Where is the big bear?','Shh —','inside the tree cave!','The bear curls into a big round ball,','snore — snore —','sleeping so sweetly.','Why sleep the whole winter?','Winter is too cold,','the berries are gone, the fish are hiding,','there is hardly anything to eat.','But the bear is clever —','in autumn it ate and ate,','storing nutrition in its body,','like carrying a big bag of food.','Then it crawls into the cave, closes its eyes,','and lives slowly on the stored food,','all through the winter.','When spring flowers open,','the bear stretches a great big stretch,','rubs its eyes, and comes out!','That long sleep is called hibernation.'], sci=True))

# ---------- 12-06 周日 ----------
D1.append(S('2026-12-06-science-cn', '2026年12月6日 · 星期日', '12/06',
    '🔬 下雪后为什么静悄悄（0-1岁）', 'zh',
    '下雪的早晨，世界好像被按了静音键：脚步声轻了，车声远了，连风都轻轻地走。是谁给世界盖了「隔音被子」？',
    '刚落的雪松蓬蓬的，里面有好多小空隙，像海棉一样把声音吸了进去。所以下雪后，世界听起来特别安静。',
    ['下了一夜雪。','早晨，宝宝醒来，','咦，外面好安静呀。','平时汪汪的车声呢？','变远了，闷闷的。','平时嗒嗒的脚步声呢？','变轻了，软软的。','是谁动了手脚呀？','是雪！','刚落下来的雪，松松的，','一朵朵雪花中间，','藏着好多好多小空隙。','声音跑进去，','就被小空隙抓住啦，','跳不出来，传不远。','像给大地盖了一床，','厚厚的隔音被子。','所以雪后的世界，','静静的，软软的，','连太阳都轻轻的。','等雪被踩实了，','小空隙瘪下去，','声音就又会跑回来啦。'], sci=True))
D1.append(S('2026-12-06-science-en', 'December 6, 2026 · Sunday', '12/06',
    '🔬 Science Story (0-1 yr): Why the World Is Quiet After Snow', 'en',
    'On a snowy morning the world seems to be on mute: footsteps soften, cars sound far away, even the wind tiptoes. Who tucked the world under a "sound blanket"?',
    'Fresh snow is fluffy, full of tiny air pockets like a sponge. They soak up sounds, so the world sounds extra quiet after snow.',
    ['Snow fell all night.','Morning — baby wakes up,','huh, it is so quiet outside!','Where are the everyday car sounds?','Far away, muffled.','Where are the tap-tap footsteps?','Soft, padded.','Who did this?','It is the snow!','Fresh snow is loose and fluffy,','and between the snowflakes,','hide lots and lots of tiny air pockets.','When sounds run in,','the little pockets catch them,','they cannot bounce out or travel far.','Like a thick sound-blanket,','tucked over the earth.','So after snow, the world is','quiet, soft,','even the sun feels gentle.','Once the snow is packed down,','the pockets go flat,','and the sounds come bouncing back!'], sci=True))

# ---------- 12-07 周一 ----------
D1.append(S('2026-12-07-science-cn', '2026年12月7日 · 星期一', '12/07',
    '🔬 晒过太阳的被子为什么香香的（0-1岁）', 'zh',
    '被子在阳台上晒了一天太阳，晚上盖上去——香香的，暖暖的，像装着一小块阳光！太阳味是哪里来的？',
    '晒太阳时，太阳的热把被子里的潮气赶跑了，阳光里的光还会帮被子「洗澡杀菌」。干干爽爽又干净的被子，闻起来就有暖暖的「太阳味」。',
    ['早晨，妈妈抱起被子，','挂在阳台上。','被子舒舒服服，','晒了一整天太阳。','太阳摸摸它，','把藏在里面的潮气，','一点点赶跑了。','阳光的光线，','还帮被子洗了个「光澡」，','把小小的不干净都赶走。','晚上，妈妈铺床，','宝宝一钻进去——','哇，香香的！','暖暖的！','像里面装了一小块阳光。','这就是「太阳味」呀：','干干的，爽爽的，','还有一点点暖暖的甜。','晒过太阳的被子，','是太阳留给宝宝的，','一个香香的抱抱。'], sci=True))
D1.append(S('2026-12-07-science-en', 'December 7, 2026 · Monday', '12/07',
    '🔬 Science Story (0-1 yr): Why Sun-Dried Blankets Smell Sweet', 'en',
    'The blanket sunbathed on the balcony all day. At night, snuggle in — it smells sweet and feels warm, like holding a little piece of sunshine! Where does "sunshine smell" come from?',
    'The sun\'s heat chases away the dampness inside the blanket, and sunlight helps clean it. A dry, fresh, clean blanket smells warmly of sunshine.',
    ['In the morning, Mommy takes the blanket','and hangs it on the balcony.','The blanket settles comfortably,','sunning all day long.','The sun pats it gently,','chasing the dampness hiding inside,','bit by bit, away.','The rays of sunlight','give the blanket a "light bath",','washing the tiny unwanteds away.','At night, Mommy makes the bed,','baby snuggles in —','wow, it smells sweet!','So warm!','Like a little piece of sunshine inside.','That is the "sunshine smell":','dry, fresh,','with a hint of warm sweetness.','A sun-dried blanket','is a fragrant hug','the sun leaves for baby.'], sci=True))
