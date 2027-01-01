import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { apiRequest, quickLogin, quickRegister } from "./api";
import { LAB_DEFINITIONS } from "./labs";
import "./styles.css";

function ShopOverview({ token, onResult }) {
  const [products, setProducts] = useState([]);
  const [cart, setCart] = useState([]);
  const [orders, setOrders] = useState([]);

  const refreshProducts = async () => {
    const res = await apiRequest("/products");
    if (res.ok && Array.isArray(res.data)) setProducts(res.data);
  };

  useEffect(() => {
    refreshProducts();
  }, []);

  return (
    <div>
      <h2>Security Lab Shop</h2>
      <p className="muted">Deliberately vulnerable branches are for learning only. Pick any Lab tab on the left to test exploits and fixes from localhost.</p>
      <div className="row">
        <button onClick={refreshProducts}>Refresh products</button>
        <button disabled={!token} onClick={async () => { const r = await onResult(apiRequest("/cart", { token })); if (r?.ok) setCart(r.data); }}>Load cart</button>
        <button disabled={!token} onClick={async () => { const r = await onResult(apiRequest("/orders", { token })); if (r?.ok) setOrders(r.data); }}>Load orders</button>
      </div>
      <ul>
        {products.map((product) => (
          <li key={product.id}>
            #{product.id} {product.name} — ${Number(product.price).toFixed(2)} (stock: {product.stock}){" "}
            {token && (
              <button onClick={() => onResult(apiRequest("/cart/items", { method: "POST", token, body: { product_id: product.id, quantity: 1 } }))}>
                Add to cart
              </button>
            )}
          </li>
        ))}
      </ul>
      {cart.length > 0 && <pre className="code">Cart: {JSON.stringify(cart, null, 2)}</pre>}
      {orders.length > 0 && <pre className="code">Orders: {JSON.stringify(orders, null, 2)}</pre>}
    </div>
  );
}

function App() {
  const [activeTab, setActiveTab] = useState("shop");
  const [token, setToken] = useState("");
  const [currentUser, setCurrentUser] = useState("");
  const [username, setUsername] = useState("alice");
  const [password, setPassword] = useState("Shopper!Pass123");
  const [result, setResult] = useState(null);

  const handleResult = async (promise) => {
    const res = await promise;
    setResult(res);
    return res;
  };

  const doLogin = async (u = username, p = password) => {
    const res = await handleResult(quickLogin(u, p));
    if (res?.ok && res.data?.access_token) {
      setToken(res.data.access_token);
      setCurrentUser(u);
    }
  };

  const doRegister = async () => {
    await handleResult(quickRegister(username, password));
  };

  const doLogout = async () => {
    if (token) await handleResult(apiRequest("/auth/logout", { method: "POST", token }));
    setToken("");
    setCurrentUser("");
  };

  const activeLab = LAB_DEFINITIONS.find((l) => l.id === activeTab);
  const ActiveComponent = activeLab?.component;

  return (
    <div className="layout">
      <nav className="sidebar">
        <h2>Security Lab UI</h2>
        <button
          className={`tab-btn ${activeTab === "shop" ? "active" : ""}`}
          onClick={() => setActiveTab("shop")}
        >
          Shop Overview
        </button>
        <hr />
        {LAB_DEFINITIONS.map((lab) => (
          <button
            key={lab.id}
            className={`tab-btn ${activeTab === lab.id ? "active" : ""}`}
            onClick={() => setActiveTab(lab.id)}
          >
            {lab.label}
          </button>
        ))}
      </nav>

      <main className="content">
        <div className="auth-bar">
          <strong>Auth:</strong>
          <input style={{ width: 110 }} value={username} onChange={(e) => setUsername(e.target.value)} placeholder="username" />
          <input style={{ width: 130 }} type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="password" />
          <button className="primary" onClick={() => doLogin()}>Login</button>
          <button onClick={doRegister}>Register</button>
          <button onClick={() => { setUsername("alice"); setPassword("Shopper!Pass123"); doLogin("alice", "Shopper!Pass123"); }}>alice</button>
          <button onClick={() => { setUsername("bob"); setPassword("Shopper!Pass123"); doLogin("bob", "Shopper!Pass123"); }}>bob</button>
          <button onClick={() => { setUsername("admin"); setPassword("Admin!Pass123"); doLogin("admin", "Admin!Pass123"); }}>admin</button>
          {token && <button onClick={doLogout}>Logout ({currentUser})</button>}
        </div>

        {activeTab === "shop" ? (
          <ShopOverview token={token} onResult={handleResult} />
        ) : (
          ActiveComponent && <ActiveComponent token={token} onResult={handleResult} />
        )}

        {result && (
          <div className="response-box">
            <div>
              <strong>Last Response:</strong>{" "}
              <code>{result.method} {result.url}</code> —{" "}
              <span className={result.ok ? "status-ok" : "status-err"}>
                HTTP {result.status || "NETWORK ERROR"}
              </span>
            </div>
            {result.error && <pre>{result.error}</pre>}
            <pre>{typeof result.data === "string" ? result.data : JSON.stringify(result.data, null, 2)}</pre>
            {result.headers && Object.keys(result.headers).length > 0 && (
              <details style={{ marginTop: 6 }}>
                <summary className="muted">Response headers</summary>
                <pre>{JSON.stringify(result.headers, null, 2)}</pre>
              </details>
            )}
          </div>
        )}
      </main>
    </div>
  );
}

createRoot(document.getElementById("root")).render(<App />);
