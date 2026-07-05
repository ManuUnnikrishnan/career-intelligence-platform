import { useState } from "react";
import axios from "axios";
import "./style.css";

function App() {
  const [form, setForm] = useState({
    name: "",
    branch: "",
    skills: "",
    interests: "",
    dream: "",
  });

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async () => {
    try {
      setLoading(true);

      const res = await axios.post(
        "http://127.0.0.1:8000/analyze",
        form
      );

      setResult(res.data);
    } catch (err) {
      alert("Backend not running!");
      console.log(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">

      <h1>Career Intelligence Platform</h1>
      <p>Discover your best career path.</p>

      <input
        name="name"
        placeholder="Name"
        onChange={handleChange}
      />

      <input
        name="branch"
        placeholder="Branch"
        onChange={handleChange}
      />

      <input
        name="skills"
        placeholder="Skills (comma separated)"
        onChange={handleChange}
      />

      <input
        name="interests"
        placeholder="Interests"
        onChange={handleChange}
      />

      <input
        name="dream"
        placeholder="Dream Career"
        onChange={handleChange}
      />

      <button onClick={handleSubmit}>
        {loading ? "Analyzing..." : "Analyze Career"}
      </button>

      {result && (
        <div className="result">

          <h2>{result.message}</h2>

          <h3>Career Readiness Score</h3>
          <p>{result.score}%</p>

          <h3>Top Career Recommendations</h3>

          <ul>
            {result.top_careers.map((career, index) => (
              <li key={index}>{career}</li>
            ))}
          </ul>

          <h3>Skill Gap</h3>

          <ul>
            {result.skill_gap.map((skill, index) => (
              <li key={index}>{skill}</li>
            ))}
          </ul>

          <h3>Learning Roadmap</h3>

          <ol>
            {result.roadmap.map((step, index) => (
              <li key={index}>{step}</li>
            ))}
          </ol>

        </div>
      )}

    </div>
  );
}

export default App;