import config
import telebot

bot = telebot.TeleBot(config.token)

saved_photo = None

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram-бот. Напиши \n/commands, чтобы увидеть список доступных команд.")


@bot.message_handler(commands=['hi',])
def send_welcome(message):
    bot.reply_to(message, """\
Привет! Я EchoBot.
Я здесь, чтобы повторять ваши добрые слова. Просто напишите что-нибудь приятное, и я скажу вам то же самое!\
""")

@bot.message_handler(commands=['commands'])
def commands(message):
    bot.reply_to(message, "Доступные команды:\n/start - начать\n/help - помощь\n/info - информация\n/commands - список команд\n/joke - шутка\n/fact - интересный факт\n/car - информация о машине\n/printph - напечатать сохраненное фото, чтобы сохранить фото его просто надо прислать")


@bot.message_handler(commands=['info'])
def info(message):
    bot.reply_to(message, "Это простой эхо-бот. Отправьте мне любое сообщение, и я повторю его обратно вам.")

@bot.message_handler(commands=['joke'])
def joke(message):
    bot.reply_to(message, "Почему программисты не любят природу? Потому что в ней слишком много bugs!")

@bot.message_handler(commands=['fact'])
def fact(message):
    bot.reply_to(message, "Знаете ли вы, что первый компьютерный вирус был создан в 1986 году? Он назывался 'Brain'.") 

@bot.message_handler(content_types=["photo"])
def photo(message):
    global saved_photo
    bot.reply_to(message, "Спасибо за фото! Я не могу его увидеть, но я уверен, что оно замечательное!")   
    saved_photo = message.photo[-1]
    bot.reply_to(message, "Фото получено и сохранено!")        

@bot.message_handler(commands=['printph'])
def print_photo(message):
    global saved_photo
    if saved_photo is None:
        bot.reply_to(message, "Нет сохраненного фото. Пожалуйста, отправьте фото и используйте команду /saveph для сохранения.")
        return
    else:
        bot.send_photo(message.chat.id, saved_photo.file_id, caption="Ваше сохранённое фото:")


class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def info(self):
        return f"Машина: {self.brand}, цвет: {self.color}"

@bot.message_handler(commands=['car'])
def car_info(message):
    args = telebot.util.extract_arguments(message.text)
    parts = args.split()
    if len(parts) < 2:
        bot.reply_to(message, "Пожалуйста, укажите цвет и марку машины через пробел. Пример: /car красный BMW")
        return
    color, brand = parts[0], ' '.join(parts[1:])
    car = Car(color, brand)
    bot.reply_to(message, car.info())


@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)

bot.polling(none_stop=True)
