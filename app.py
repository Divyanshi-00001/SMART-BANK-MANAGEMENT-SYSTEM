
import streamlit as st
import sqlite3, uuid, bcrypt
import pandas as pd
import plotly.express as px

DB="bank.db"

def conn():
    c=sqlite3.connect(DB, check_same_thread=False)
    c.execute("""CREATE TABLE IF NOT EXISTS accounts(
    account_no TEXT PRIMARY KEY,
    name TEXT,email TEXT,pin TEXT,balance REAL DEFAULT 0,is_admin INTEGER DEFAULT 0)""")
    c.execute("""CREATE TABLE IF NOT EXISTS transactions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_no TEXT,type TEXT,amount REAL,
    created TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    return c

db=conn()

st.set_page_config(page_title="Bank Management System", page_icon="🏦", layout="wide")

if "user" not in st.session_state:
    st.session_state.user=None

def create_account(name,email,pin,is_admin=0):
    acc=str(uuid.uuid4())[:8].upper()
    hp=bcrypt.hashpw(pin.encode(), bcrypt.gensalt()).decode()
    db.execute("INSERT INTO accounts VALUES(?,?,?,?,?,?)",(acc,name,email,hp,0,is_admin))
    db.commit()
    return acc

def login(acc,pin):
    r=db.execute("SELECT * FROM accounts WHERE account_no=?",(acc,)).fetchone()
    if r and bcrypt.checkpw(pin.encode(), r[3].encode()):
        return r
    return None

st.title("🏦 Smart Bank Management System")

if st.session_state.user is None:
    tab1,tab2=st.tabs(["Login","Register"])

    with tab1:
        acc=st.text_input("Account Number")
        pin=st.text_input("PIN",type="password")
        if st.button("Login"):
            u=login(acc,pin)
            if u:
                st.session_state.user=u
                st.rerun()
            else:
                st.error("Invalid credentials")

    with tab2:
        name=st.text_input("Name")
        email=st.text_input("Email")
        pin=st.text_input("4 Digit PIN",type="password",key="rpin")
        admin=st.checkbox("Create as Admin")
        if st.button("Create Account"):
            acc=create_account(name,email,pin,1 if admin else 0)
            st.success(f"Account Created: {acc}")
else:
    u=st.session_state.user
    menu=st.sidebar.selectbox("Menu",
        ["Dashboard","Deposit","Withdraw","Transactions","Analytics","Admin","Logout"])

    if menu=="Dashboard":
        bal=db.execute("SELECT balance FROM accounts WHERE account_no=?",(u[0],)).fetchone()[0]
        st.metric("Balance", f"₹{bal:,.2f}")
        st.write("Account:",u[0])

    elif menu=="Deposit":
        amt=st.number_input("Amount",min_value=1.0)
        if st.button("Deposit"):
            db.execute("UPDATE accounts SET balance=balance+? WHERE account_no=?",(amt,u[0]))
            db.execute("INSERT INTO transactions(account_no,type,amount) VALUES(?,?,?)",(u[0],"Deposit",amt))
            db.commit()
            st.success("Deposited")

    elif menu=="Withdraw":
        amt=st.number_input("Withdraw Amount",min_value=1.0)
        if st.button("Withdraw"):
            bal=db.execute("SELECT balance FROM accounts WHERE account_no=?",(u[0],)).fetchone()[0]
            if amt>bal:
                st.error("Insufficient Balance")
            else:
                if amt>=10000:
                    st.warning("⚠ Fraud Alert: Large withdrawal detected")
                db.execute("UPDATE accounts SET balance=balance-? WHERE account_no=?",(amt,u[0]))
                db.execute("INSERT INTO transactions(account_no,type,amount) VALUES(?,?,?)",(u[0],"Withdraw",amt))
                db.commit()
                st.success("Withdrawn")

    elif menu=="Transactions":
        df=pd.read_sql_query("SELECT * FROM transactions WHERE account_no=? ORDER BY id DESC",db,params=(u[0],))
        st.dataframe(df,use_container_width=True)

    elif menu=="Analytics":
        df=pd.read_sql_query("SELECT type,amount FROM transactions WHERE account_no=?",db,params=(u[0],))
        if not df.empty:
            fig=px.pie(df,names="type",values="amount",title="Spending Analytics")
            st.plotly_chart(fig,use_container_width=True)
            dep=df[df["type"]=="Deposit"]["amount"].sum()
            wd=df[df["type"]=="Withdraw"]["amount"].sum()
            if dep>0:
                st.info(f"AI Insight: You have spent {(wd/dep)*100:.1f}% of deposited funds.")
        else:
            st.info("No transactions yet")

    elif menu=="Admin":
        if u[5]!=1:
            st.error("Admin access only")
        else:
            st.subheader("All Users")
            df=pd.read_sql_query("SELECT account_no,name,email,balance,is_admin FROM accounts",db)
            st.dataframe(df,use_container_width=True)

    elif menu=="Logout":
        st.session_state.user=None
        st.rerun()
