import telebot
import base_2
import app_api02
import requests
import TMDB_app
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

#telebot.apihelper.proxy = {
#   'https': 'socks5h://127.0.0.1:2080'}
bot = telebot.TeleBot(base_2.TOKEN)

print("bot created...")

@bot.message_handler(commands=["start"])
def say_hello(message):
    bot.send_message(message.chat.id, text="Welcome")

@bot.message_handler(commands=["about"])
def about(message):
    bot.send_message(message.chat.id, text="Movieverse is a movies and TV series discovery bot.")



@bot.message_handler(commands=["menu"])
def show_menu(message):
    markup = telebot.types.ReplyKeyboardMarkup(row_width=2)
    btn1 = telebot.types.KeyboardButton(text="Serch")
    btn2 = telebot.types.KeyboardButton(text="Popular" )
    btn3 = telebot.types.KeyboardButton(text="Help")
    btn4 = telebot.types.KeyboardButton(text="Return")
    markup.add(btn1, btn2, btn3, btn4)

    bot.send_message(message.chat.id, text="یکی از گزینه های زیر را انتخاب کنید", reply_markup=markup)

def serch_movie(message):
    msg = bot.send_message(message.chat.id, text="Enter the movie or TV show name: ")
    bot.register_next_step_handler(msg, show_movie_info)

def show_movie_info(message):
    movie_name = message.text
    result = TMDB_app.get_movie_info_by_name(movie_name)
    print(result)
    print(type(result))
    if result == "ERROR":
        bot.send_message(message.chat.id, text="API ERROR")
        return
    if len(result) == 0:
        bot.send_message(message.chat.id, text="No movie found")
        return
    keyboard = InlineKeyboardMarkup()
    for movie in result:
        button = InlineKeyboardButton(text=f"{movie["title"]} ({movie["year"]})", callback_data = str(movie["id"]))
        keyboard.add(button)
    bot.send_message(message.chat.id, text="choose a movie", reply_markup=keyboard)
        

def popular_movie(message):
    result = TMDB_app.get_top_movies()
    bot.send_message(message.chat.id, text=f"{result[0]}/n{result[1]}/n{result[2]}/n{result[3]}/n{result[4]}")
    



@bot.message_handler(func=lambda message : True)
def response_menu(message):
    if message.text == "Serch":
        serch_movie(message)
    elif message.text == "Popular":
        msg_1 = bot.send_message(message.chat.id, text="Our top 5 Movies Recommendations: ")
        bot.register_next_step_handler(msg_1, popular_movie)


    elif message.text == "Help":
        temp = "MovieVerse Help" \
        "Serch: Find movies and TV shows by name" \
        "Popular: Explore popular movies and series." \
        "About: Learn about the bot using/about." \
        "Movie Details: Select a title to view its information."
        bot.send_message(message.chat.id, text=temp)

    elif message.text == "Return":
        markup = telebot.types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, text="بازگشت به منوی اصلی",reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def movie_details(call):

    movie_id = call.data

    result = TMDB_app.get_movie_info_by_id(movie_id)

    if result == "ERROR":
        bot.send_message(call.message.chat.id, "API Error!")
        return

    bot.send_message(
        call.message.chat.id,
        text=f"Title: {result[0]}\n"
             f"Year: {result[1]}\n"
             f"Rating: {result[3]}\n"
             f"Genre: {result[4]}"
    )

    bot.answer_callback_query(call.id)


if __name__ == "__main__":
    bot.infinity_polling()