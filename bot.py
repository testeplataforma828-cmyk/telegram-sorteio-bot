import random
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

TOKEN = https://core.telegram.org/bots/api

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎉 Bot de Sorteio ativo!\n\n"
        "Comandos:\n"
        "/sorteio <quantidade> – realizar sorteio (apenas admins)"
    )

# /sorteio
async def sorteio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    user = update.effective_user

    # Verifica se é grupo
    if chat.type not in ["group", "supergroup"]:
        await update.message.reply_text("❌ Esse comando só funciona em grupos.")
        return

    # Verifica se é admin
    member = await context.bot.get_chat_member(chat.id, user.id)
    if member.status not in ["administrator", "creator"]:
        await update.message.reply_text("❌ Apenas administradores podem iniciar sorteios.")
        return

    # Quantidade de vencedores
    try:
        qtd = int(context.args[0])
    except (IndexError, ValueError):
        await update.message.reply_text("❌ Use: /sorteio <quantidade>")
        return

    if qtd <= 0:
        await update.message.reply_text("❌ A quantidade deve ser maior que zero.")
        return

    # Pega membros do grupo (limitação da API)
    members = []
    async for member in context.bot.get_chat_administrators(chat.id):
        members.append(member.user)

    if len(members) < qtd:
        await update.message.reply_text("❌ Participantes insuficientes.")
        return

    winners = random.sample(members, qtd)

    msg = "🏆 **RESULTADO DO SORTEIO** 🏆\n\n"
    for i, winner in enumerate(winners, start=1):
        msg += f"{i}️⃣ @{winner.username or winner.first_name}\n"

    await update.message.reply_text(msg, parse_mode="Markdown")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("sorteio", sorteio))

    print("🤖 Bot de sorteio rodando...")
    app.run_polling()

if __name__ == "__main__":
    main()
