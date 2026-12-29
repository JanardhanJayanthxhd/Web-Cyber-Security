import React from "react";
import { createRoot } from "react-dom/client";

function App() {
  const [products, setProducts] = React.useState([]);

  React.useEffect(() => {
    fetch("http://127.0.0.1:8000/products")
      .then((response) => response.json())
      .then(setProducts);
  }, []);

  return (
    <main>
      <h1>Security Lab Shop</h1>
      <p>Deliberately vulnerable branches are for learning only.</p>
      <ul>
        {products.map((product) => (
          <li key={product.id}>
            {product.name} - ${product.price.toFixed(2)}
          </li>
        ))}
      </ul>
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);
