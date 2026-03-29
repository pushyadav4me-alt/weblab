// TodoInput.jsx
import React from "react";

const TodoInput = ({ value, onChange, onAdd, isEditing }) => {
  return (
    <div>
      <input
        type="text"
        placeholder="Enter todo..."
        value={value}
        onChange={onChange}
        style={{ padding: "5px", width: "200px" }}
      />

      <button onClick={onAdd} style={{ marginLeft: "10px" }}>
        {isEditing ? "Update" : "Add"}
      </button>
    </div>
  );
};

export default TodoInput;
