// App.js
import React, { useState } from "react";
import CustomInput from "./customInput";

const App = () => {
  const [isLogin, setIsLogin] = useState(true);

  const [formData, setFormData] = useState({
    name: "",
    email: "",
    password: "",
  });

  // Handle input change
  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  // Handle submit
  const handleSubmit = (e) => {
    e.preventDefault();

    if (isLogin) {
      console.log("Login Data:", formData);
    } else {
      console.log("Register Data:", formData);
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>{isLogin ? "Login" : "Register"}</h2>

      <form onSubmit={handleSubmit}>
        {/* Show name only in register */}
        {!isLogin && (
          <CustomInput
            label="Name"
            type="text"
            name="name"
            value={formData.name}
            onChange={handleChange}
          />
        )}

        <CustomInput
          label="Email"
          type="email"
          name="email"
          value={formData.email}
          onChange={handleChange}
        />

        <CustomInput
          label="Password"
          type="password"
          name="password"
          value={formData.password}
          onChange={handleChange}
        />

        <button type="submit" style={{ padding: "5px 10px" }}>
          {isLogin ? "Login" : "Register"}
        </button>
      </form>

      <br />

      <button onClick={() => setIsLogin(!isLogin)}>
        Switch to {isLogin ? "Register" : "Login"}
      </button>
    </div>
  );
};

export default App;
