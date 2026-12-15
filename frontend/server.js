const express = require("express");
const path = require("path");

const app = express();
const PORT = 3000;

// Flask backend address (inside docker compose it is the service name "backend")
const BACKEND_URL = process.env.BACKEND_URL || "http://localhost:5000";

app.set("view engine", "ejs");
app.set("views", path.join(__dirname, "views"));
app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, "public")));

// Show the form
app.get("/", (req, res) => {
  res.render("form", { message: null, error: null, name: "", email: "" });
});

// Form is submitted here, then sent to the Flask backend
app.post("/submit", async (req, res) => {
  const name = req.body.name || "";
  const email = req.body.email || "";

  try {
    const response = await fetch(`${BACKEND_URL}/submit`, {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ name, email }),
    });
    const data = await response.json();

    if (response.ok) {
      return res.render("form", { message: data.message, error: null, name: "", email: "" });
    }
    return res.render("form", { message: null, error: data.message, name, email });
  } catch (err) {
    return res.render("form", {
      message: null,
      error: `Could not reach the backend: ${err.message}`,
      name,
      email,
    });
  }
});

app.listen(PORT, "0.0.0.0", () => {
  console.log(`Frontend running on port ${PORT}, backend: ${BACKEND_URL}`);
});
