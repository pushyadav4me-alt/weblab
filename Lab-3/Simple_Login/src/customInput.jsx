// CustomInput.js
import React from "react";

const CustomInput = ({ label, type, value, onChange, name }) => {
  return (
    <div style={{ marginBottom: "10px" }}>
      <label>{label}</label>
      <br />
      <input
        type={type}
        name={name}
        value={value}
        onChange={onChange}
        style={{ padding: "5px", width: "200px" }}
      />
    </div>
  );
};

export default CustomInput;
