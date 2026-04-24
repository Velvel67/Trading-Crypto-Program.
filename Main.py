import time
import datetime
from pycoingecko import CoinGeckoAPI

"""
Many people want to invest into Cryptos/stocks but are afraid of losing the money they put in. 
The problem is that beginners don't have a safe way to track if they are trading properly, this 
is defective as you don't want to lose everything when you start, or else you won't be able to continue. 

My program solves this by allowing the user to buy a large Crypto for any sum of money, by inputting a crypto name and amount in usd,
and track their original investment using real price data, from coingeckos free module in the python library. The program calculates the users Profit
or Loss based on the cryptos live market cap and outputs this into the terminal as well as a saved file. 

"""

###############################################

cg = CoinGeckoAPI() # Initialize CoinGecko API client

cryptos = ['bitcoin', 'ethereum', 'solana'] # List of cryptocurrencies to track
prices = {} # Dictionary to relate prices to 'coin'
for coin in cryptos: # get price data for each coin in cryptos list
    price_data = cg.get_price(ids=coin, vs_currencies='usd') #Code to actually fetch price data using CoinGeckoAPI
    prices[coin] = price_data[coin]["usd"] #populate dictionary with price data

#Function to buy crypto
def buy_crypto(): 
    input1 = input("Which Crypto would you like to buy (bitcoin, ethereum, solana, none)? ").strip().lower() #get user input

    if input1 in cryptos: #if input is valid ask for amount 
        try:
            input2 = float(input("Enter the amount in USD you would like to invest: "))
        except ValueError:
            print("Come on bro, that ain't a number... Project Over!")
            return None, None

        return input1, input2  # return the coin and amount

    return None, None #if user inputs 'none' or invalid coin, returns None values(cancels rest of functions)

#tracking function
def track_BTC(amountUSD,coin): 
    if amountUSD is None: #if buy_crypto returned None values, skip rest of function
        print("oh, damn!")
    else:
        price = prices[coin]
        invested_amount = round(amountUSD / price, 8) #converts amount in USD to amount in crypto
        time_bought = datetime.datetime.now() #get time of purchase using datetime module
        time_bought_rounded = time_bought.replace(microsecond=0) #round time to seconds
        print(f"You have bought {invested_amount} {coin} for ${amountUSD} USD\nat approximately {time_bought_rounded}") #simple print statement for terminal

        return invested_amount #return amount invested, used for 
        
#check profit and loss function
def check_pnl(Crypto_owned, amount_invested,coin):
    if Crypto_owned is None: #if track_BTC returned None, skip rest of function
        pass
    else:
        current_price = prices[coin]
        current_value = Crypto_owned * current_price #calculate current value of crypto owned
        pnl = float(current_value) - float(amount_invested) #calculate profit and loss

        with open("pnl_history.txt", "a") as file: #simple file write to log pnl history
            file.write(
                f"{coin} | owned={Crypto_owned} | invested={amount_invested} | "
                f"current_price={current_price} | PnL={pnl}\n"
                )
        time.sleep(2) #slows down terminal(looks smoother)
        return pnl #return pnl value
    

coin,amountUSD = buy_crypto() #declares coin, amountUSD variables from buy_crypto function
Cryptoamount = track_BTC(amountUSD,coin) #declares Cryptoamount variable from track_BTC function
PnlCheck = check_pnl(Cryptoamount,amountUSD,coin) #get PnL value for while loop

running = isinstance(PnlCheck, float) #while loop starts if PNLcheck is a float value(i.e. user bought crypto)

while running: #while loop, goes till user quits 
    input3 = input("Type 'pnl' to check your PnL, or 'quit' to exit: ").strip().lower()

    if input3 == "pnl":
        ProfitnLoss = round(PnlCheck,2)
        print(f"Your current PnL is: ${ProfitnLoss}")
    elif input3 == "quit":
        print("Thank you using my program! See ya!")
        break
    else:
        print("Unknown command. Try again.")

##############################################



