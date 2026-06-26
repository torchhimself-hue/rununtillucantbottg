import telebot
from telebot import types
from telebot.types import InlineKeyboardMarkup

bot = telebot.TeleBot("8959833359:AAH4cYxXYIiQJZO5l45cra0vfqIyRxnNILE")

@bot.message_handler(commands=['start'])
def hello(message):
    bot.send_message(message.chat.id,"🏍приветстую!🏍")
    bot.send_message(message.chat.id, "бот привязан к ролевой <b>run till u cant</b>. нажмите /info для получения нужной вам информации. остальные подробности находятся в нашем инфо. канале @rununtilucantVIV, там же и занятые роли. будем рады видеть в наших рядах новых участников!!", parse_mode="html")

@bot.message_handler(commands=['info'])
def info(message):
    markup: InlineKeyboardMarkup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🛞 правила", callback_data="rules"))
    markup.add(types.InlineKeyboardButton("🏍 сюжет", callback_data="story"))
    markup.add(types.InlineKeyboardButton("✨ шаблон анкеты", callback_data="template"))
    markup.add(types.InlineKeyboardButton("🕶 faq", callback_data="faq"))
    markup.add(types.InlineKeyboardButton("🔥 связаться с владельцем", callback_data="own"))
    bot.reply_to(message,"здесь вы можете ознакомиться с важной информацией перед вступлением✨" , reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "rules":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅ Назад", callback_data="back"))
        bot.edit_message_text(
            """
<b>🏍 флудовая часть:</b>
    <i>1. уважайте личные границы.</i>
    <i>2. файлы с шок-контентом запрещены.</i>
    <i>3. спам (3+ гифки, одинаковые соо, подобное) — нельзя.</i>
    <i>4. не добавлять других без разрешения старших по званию.</i>
    <i>5. рекламы других чатов — только с одобрением администрации.</i>
    <i>6. триггерные темы под спойлером.</i>
    <i>7. политика, религия — можно, без давления.</i>
    <i>8. !!!!СТОРОГО 15+.</i>
<b>🕶 ролевая часть</b>
    <i>1. литературный стиль. без звездочек, скобочек.</i>
    <i>2. вредить чужим персонажам без ранней договоренность запрещено.</i>
    <i>3. неприятное под спойлером. код: шарль </i>
    <i>4. 18+ — исключительно при хорошем уровне отыгрывания.</i>
    <i>5. отсутствие сорола не учитывается при чистке.  <b>(исключение: сорол вышел на неделе и должен был отписать пост до этого)</b></i>
    <i>6. флуд в ролевой части запрещен.</i>
    <i>7. адержка поста (отписан позже четверга) — варн вам.</i>
    <i>8. сначала АНКЕТА, после пост.</i>
    <i>9. НИКАКИХ фан-персонажей.</i>
            """,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=markup,
            parse_mode="html"
        )

    elif call.data == "story":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅ Назад", callback_data="back"))

        bot.edit_message_text(
            """
            🏍<b>Vento di Viterbo</b>🏍
            в конце 90ых небольшая группа людей, уставших от сковывающих правил, регламентов и показной «правильности», объединилась и создала свой маленький любительский клуб — Vento di Viterbo. никаких строгих правил, федераций, людишек "выше", что решали все за них.
            со временем он ставал больше: с 5ти постоянных участников до 15ти с вечным потоком молодняка, что пытается пробиться среди устоявших стариков.
            ежегодно с ранней весны по позднюю осень, когда листва полностью уже опала, за городком Витербо проводятся гонки от одного до двух раз на месяц. чемпиону выделяется сертификат в виде 5000 евро в мотосторе, на каждой победе выдаются небольшие сертификаты или денежные призы.
            юнцы никогда не слушают рассказы о клубе полностью, их интересует лишь призы, возможность практики езды и связей. да стоя на стартовой решётке квалификации, они начинают понимать: их предупреждали не зря. более опытные гонщики, про которых ходят легенды и слухи по всему падоку, могут позвольт себе подрезать, спровоцировать аварию и не обратить внимания на красные флажки. и никто ничего сделать, сказать им не сможет, ибо из писанных правил здесь лишь:
            <i>1. никакого оружия на трассе. код: ест</i>
            <i>2. разборки после гонки не поощеряются.</i>
            <i>3. исправный мотоцикл.</i>
            <a href="https://www.notion.so/run-untill-u-can-t-VIV-30c5af7d80ca80d088d9ce231a772a85"> остальной сюжет здесь.</a>
            """,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=markup,
            parse_mode="html",
            disable_web_page_preview=True
        )

    elif call.data == "template":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅ Назад", callback_data="back"))
        bot.edit_message_text(
            """
<i>1. имя фамилия; возраст.</i>
<i>2. роль. <b>(пример: гонщик, инженер)</b>.</i>
<i>3. дополнение к роли. <b>(пример: гонщик - новичок; ВАГ - инфлюенсер)</b>.</i>
<i>4. кратко о роли. <b>(характер, важные моменты)</b>.</i>
<i>5. фото 16:9.</i> код: собак
            """,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=markup,
            parse_mode = "html",
        )

    elif call.data == "faq":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅ Назад", callback_data="back"))

        bot.edit_message_text(
            """
            1. <i>почему меньше 15ти нельзя?</i> большая часть участников возрастом от 15 лет. будет не комфортно как и новым, так и старым участникам. 
2. <i>можно фан-персонажа?</i> <b>нет.</b>
3. <i>могу ли я забронировать персонажа?</i> да, до месяца. после бронь снимается.
4. <i>можно не ролить?</i> нет, у нас цениться ролевая часть больше, нежели флудовая.
            faq по ролевой <a href="https://t.me/rununtilucantVIV/25">здесь</a>.
            """,
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=markup,
            parse_mode="html",
            disable_web_page_preview=True
        )

    elif call.data == "own":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅ Назад", callback_data="back"))

        bot.edit_message_text(
            "перед вступлением прочитайте всё самое важное. лучше всего в инфо. канале, ибо информация там подробная. при вступлении у вас обязательно спросят кодовое слово. так будет понятнее: читали ли вы всё перед вступлением или нет. писать: @troch67",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=markup
        )

    elif call.data == "back":
        markup = types.InlineKeyboardMarkup()

        markup.add(types.InlineKeyboardButton("правила", callback_data="rules"))
        markup.add(types.InlineKeyboardButton("сюжет", callback_data="story"))
        markup.add(types.InlineKeyboardButton("шаблон анкет", callback_data="template"))
        markup.add(types.InlineKeyboardButton("faq", callback_data="faq"))
        markup.add(types.InlineKeyboardButton("связаться с владельцем", callback_data="own"))

        bot.edit_message_text(
            "здесь вы можете ознакомиться с <i>базовой</i> информацией перед вступлением. просим внимательно читать, в особенности сюжет. если имеются какие-либо вопросы - обращайтесь к владельцу! с радостью вам поможем.",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            reply_markup=markup,
            parse_mode="html"
        )



bot.polling(none_stop=True)