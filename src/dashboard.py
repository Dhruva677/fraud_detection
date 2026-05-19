import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.set_page_config(page_title="Online Payments Fraud Detection", page_icon="💳", layout="wide")

page_style = """
<style>
    body {
        background-color: #081229;
        color: #e8eef5;
    }
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(180deg, #0d1b35 0%, #081229 100%);
        color: #e8eef5;
    }
    [data-testid="stSidebar"] > div:first-child {
        background-color: #081229;
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 28px;
        padding: 24px;
        box-shadow: 0 30px 60px rgba(0, 0, 0, 0.18);
    }
    .stButton>button {
        background-color: #2f8bf2;
        color: white;
        border-radius: 14px;
        border: none;
        padding: 0.85rem 1rem;
    }
    .stButton>button:hover {
        background-color: #1b6cd8;
    }
    .stDataFrame table {
        background-color: rgba(255, 255, 255, 0.06);
    }
    .stDataFrame th, .stDataFrame td {
        color: #f0f5ff;
    }
    .css-1d391kg, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
        color: #f4f7ff;
    }
    .stMetricValue, .stMetricDelta {
        color: #ffffff;
    }
    .stAlert {
        border-radius: 16px;
    }
</style>
"""

st.markdown(page_style, unsafe_allow_html=True)

if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'login' not in st.session_state:
    st.session_state.login = False

st.sidebar.markdown("## 🔐 Access Portal")
st.sidebar.write("Sign in with a User ID (1-1000) to see your transaction dashboard.")

if st.session_state.login:
    st.sidebar.success(f"Logged in as {st.session_state.user_id}")
    if st.sidebar.button("Logout"):
        st.session_state.login = False
        st.session_state.user_id = None

if not st.session_state.login:
    st.markdown(
        """
        <div style='background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.12); border-radius: 28px; padding: 36px; box-shadow: 0 30px 70px rgba(0, 0, 0, 0.25);'>
            <h1 style='margin-bottom: 12px; color: #ffffff;'>Online Payments Fraud Detection system</h1>
            <p style='margin-bottom: 24px; color: #b2c1d9; font-size: 1.05rem;'>Securely view user transaction activity and detect suspicious behavior with a simple user login.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form(key='login_form'):
        st.subheader("User Authentication")
        user_input = st.number_input("User ID", min_value=1, max_value=1000, value=1, step=1)
        submit_button = st.form_submit_button("Sign In")
        if submit_button:
            st.session_state.user_id = user_input
            st.session_state.login = True

    st.markdown("---")
    st.markdown(
        """
        <div style='background: rgba(255,255,255,0.04); border-radius: 24px; padding: 24px;'>
            <h2 style='color: #ffffff;'>How it works</h2>
            <ul style='color: #c3d1e8;'>
                <li>Enter a User ID to authenticate.</li>
                <li>See recent transactions filtered for that user.</li>
                <li>Spot fraud alerts and suspicious spending quickly.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        """
        <div style='background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.12); border-radius: 28px; padding: 28px; margin-bottom: 24px;'>
            <h1 style='color: #ffffff; margin-bottom: 0.25rem;'>Welcome back</h1>
            <p style='color: #b2c1d9; margin-top: 0;'>Review user transactions, fraud alerts, and spending patterns.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    try:
        conn = sqlite3.connect('data/transactions.db')
        df = pd.read_sql_query(
            'SELECT * FROM transactions WHERE user_id = ? ORDER BY timestamp DESC LIMIT 100',
            conn,
            params=(st.session_state.user_id,),
        )
        conn.close()
    except Exception as exc:
        st.error(f"Unable to load transactions: {exc}")
        df = pd.DataFrame()

    if not df.empty:
        fraud_count = int(df['is_fraud'].sum())
        total_amount = df['amount'].sum()
        average_amount = df['amount'].mean()
        transaction_count = len(df)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Spend", f"${total_amount:,.2f}")
        col2.metric("Transactions", transaction_count)
        col3.metric("Average Ticket", f"${average_amount:,.2f}")
        col4.metric("Fraud Alerts", fraud_count)

        st.markdown("---")

        st.subheader(f"Recent Transactions for User {st.session_state.user_id}")
        display_df = df[['transaction_id', 'amount', 'merchant', 'location', 'timestamp']].copy()
        st.dataframe(display_df, width='stretch')

        st.markdown("---")
        st.write("### Analytics")
        tab1, tab2 = st.tabs(["📊 Amounts", "🛍️ Merchant Trend"])
        with tab1:
            fig = px.histogram(df, x='amount', nbins=15, title='Amount Distribution', template='plotly_dark')
            fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, width='stretch')

        with tab2:
            top_merchants = df['merchant'].value_counts().head(10)
            fig = px.bar(top_merchants, title='Top Merchants', labels={'value': 'Transactions', 'index': 'Merchant'}, template='plotly_dark')
            fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, width='stretch')

        st.markdown("---")
        st.subheader("Fraud Alerts")
        frauds = df[df['is_fraud'] == 1]
        if not frauds.empty:
            for _, row in frauds.iterrows():
                st.warning(f"**{row['transaction_id']}** | ${row['amount']:.2f} | {row['merchant']} | {row['location']}")
        else:
            st.success("No suspicious activity found in recent transactions.")
    else:
        st.warning("No transactions found for this user.")
