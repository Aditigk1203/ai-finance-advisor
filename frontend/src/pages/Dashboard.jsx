import { useEffect, useState } from "react";

export default function Dashboard({ token }) {
  const [amount, setAmount] = useState("");
  const [category, setCategory] = useState("");
  const [type, setType] = useState("expense");
  const [transactions, setTransactions] = useState([]);
  const [summary, setSummary] = useState(null);

  async function fetchData() {
    const headers = {
      Authorization: `Bearer ${token}`,
    };

    const txRes = await fetch("http://127.0.0.1:8000/transactions/", {
      headers,
    });
    const txData = await txRes.json();
    setTransactions(txData);

    const sumRes = await fetch("http://127.0.0.1:8000/transactions/summary", {
      headers,
    });
    const sumData = await sumRes.json();
    setSummary(sumData);
  }

  async function addTransaction(e) {
    e.preventDefault();

    const res = await fetch("http://127.0.0.1:8000/transactions/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        type,
        amount: parseFloat(amount),
        category,
      }),
    });

    if (res.ok) {
      setAmount("");
      setCategory("");
      fetchData();
    } else {
      alert("Error adding transaction");
    }
  }

  useEffect(() => {
    fetchData();
  }, []);

  return (
    <div style={{ maxWidth: 700, margin: "50px auto" }}>
      <h2>Dashboard</h2>

      <h3>Add Transaction</h3>
      <form onSubmit={addTransaction}>
        <select value={type} onChange={(e) => setType(e.target.value)}>
          <option value="expense">Expense</option>
          <option value="income">Income</option>
        </select>

        <input
          placeholder="Amount"
          value={amount}
          onChange={(e) => setAmount(e.target.value)}
        />

        <input
          placeholder="Category"
          value={category}
          onChange={(e) => setCategory(e.target.value)}
        />

        <button>Add</button>
      </form>

      <h3>Summary</h3>
      {summary && (
        <div>
          <p>Total Income: ₹{summary.total_income}</p>
          <p>Total Expense: ₹{summary.total_expense}</p>
          <p>Net Saving: ₹{summary.net_saving}</p>
        </div>
      )}

      <h3>Transactions</h3>
      <ul>
        {transactions.map((t) => (
          <li key={t.id}>
            {t.type} - ₹{t.amount} - {t.category}
          </li>
        ))}
      </ul>
    </div>
  );
}
