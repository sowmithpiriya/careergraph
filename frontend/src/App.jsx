import { useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [skills, setSkills] = useState([]);
  const [jobs, setJobs] = useState([]);
  const [selectedJob, setSelectedJob] = useState(null);
  const [skillGap, setSkillGap] = useState([]);
  const [loading, setLoading] = useState(false);
  const [detailsLoading, setDetailsLoading] = useState(false);
  const [error, setError] = useState("");

  const availableSkills = [
    "Python",
    "SQL",
    "Pandas",
    "Power BI",
    "Machine Learning",
    "TensorFlow",
    "Java",
    "Spring Boot",
    "React",
    "C++"
  ];

  const toggleSkill = (skill) => {
    if (skills.includes(skill)) {
      setSkills(skills.filter((item) => item !== skill));
    } else {
      setSkills([...skills, skill]);
    }
  };

  const findJobs = async () => {
  setLoading(true);
  setError("");
  setSelectedJob(null);

  try {
    const response = await fetch(
      `${API_URL}/recommendations`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          skills: skills
        })
      }
    );

    if (!response.ok) {
      throw new Error(
        "Failed to get recommendations"
      );
    }

    const data = await response.json();

    if (data.error) {
      throw new Error(data.error);
    }

    setJobs(data.recommendations || []);

  } catch (error) {
    console.error(error);

    setError(
      "Unable to get job recommendations."
    );
  } finally {
    setLoading(false);
  }
};

  const viewJobDetails = async (jobId) => {
  setDetailsLoading(true);
  setError("");

  try {
    console.log("Opening job:", jobId);

    const jobResponse = await fetch(
      `${API_URL}/jobs/${jobId}`
    );

    console.log("Job response:", jobResponse.status);

    if (!jobResponse.ok) {
      throw new Error("Could not load job details");
    }

    const jobData = await jobResponse.json();

    console.log("Job data:", jobData);

    const gapResponse = await fetch(
      `${API_URL}/users/U001/skill-gap/${jobId}`
    );

    console.log(
      "Skill gap response:",
      gapResponse.status
    );

    if (!gapResponse.ok) {
      throw new Error("Could not load skill gap");
    }

    const gapData = await gapResponse.json();

    console.log("Skill gap:", gapData);

    setSelectedJob(jobData);
    setSkillGap(gapData.missing_skills || []);

  } catch (error) {
    console.error("VIEW DETAILS ERROR:", error);

    setError(
      "Unable to load job details. Please try again."
    );
  } finally {
    setDetailsLoading(false);
  }
};

  return (
    <div className="app">

      <header>
        <h1>CareerGraph</h1>
        <p>
          Discover jobs based on your skills
        </p>
      </header>

      <main>

        {/* Skills Section */}
        <section className="skills-section">

          <h2>Your Skills</h2>

          <p className="section-description">
            Select the skills you currently have.
          </p>

          <div className="skills-container">

            {availableSkills.map((skill) => (
              <button
                key={skill}
                className={
                  skills.includes(skill)
                    ? "skill selected"
                    : "skill"
                }
                onClick={() => toggleSkill(skill)}
              >
                {skill}
              </button>
            ))}

          </div>

          <div className="selected-count">
            {skills.length} skill
            {skills.length !== 1 ? "s" : ""} selected
          </div>

          <button
            className="find-button"
            onClick={findJobs}
          >
            Find Jobs
          </button>

        </section>


        {/* Error */}
        {error && (
          <div className="error-message">
            {error}
          </div>
        )}


        {/* Recommendations */}
        <section className="results">

          <h2>Recommended Jobs</h2>

          {loading && (
            <div className="loading">
              Finding the best jobs for you...
            </div>
          )}

          {!loading &&
            jobs.length === 0 &&
            !error && (
              <div className="empty-state">
                <p>
                  Select your skills and click
                  "Find Jobs" to see recommendations.
                </p>
              </div>
            )}

          <div className="job-grid">

            {jobs.map((job) => (

              <div
                className="job-card"
                key={job.job_id}
              >

                <h3>{job.job}</h3>

                <p>
                  Matching Skills:{" "}
                  {job.matching_skills} /{" "}
                  {job.total_skills}
                </p>

                <div className="match">
                  {Number(job.match_percentage).toFixed(2)}% Match
                </div>

                <button
                  className="details-button"
                  onClick={() =>
                    viewJobDetails(job.job_id)
                  }
                >
                  View Details
                </button>

              </div>

            ))}

          </div>

        </section>


        {/* Job Details */}
        {detailsLoading && (
          <section className="details-section">
            <p>Loading job details...</p>
          </section>
        )}

        {selectedJob && !detailsLoading && (

          <section className="details-section">

            <div className="details-header">

              <div>
                <h2>{selectedJob.title}</h2>

                <p className="company">
                  {selectedJob.company}
                </p>
              </div>

              <button
                className="close-button"
                onClick={() => setSelectedJob(null)}
              >
                Close
              </button>

            </div>


            <div className="job-info">

              <div>
                <strong>Location</strong>
                <p>{selectedJob.location}</p>
              </div>

              <div>
                <strong>Level</strong>
                <p>{selectedJob.level}</p>
              </div>

            </div>


            <div className="skills-detail">

              <h3>Required Skills</h3>

              <div className="required-skills">

                {selectedJob.skills.map((skill) => (

                  <span
                    className={
                      skills.includes(skill)
                        ? "skill-badge matched"
                        : "skill-badge missing"
                    }
                    key={skill}
                  >
                    {skills.includes(skill) ? "✓ " : "✗ "}
                    {skill}
                  </span>

                ))}

              </div>

            </div>


            <div className="gap-section">

              <h3>Skills You Need to Learn</h3>

              {skillGap.length === 0 ? (

                <p className="success-message">
                  🎉 You have all the required skills
                  for this job!
                </p>

              ) : (

                <div className="missing-skills">

                  {skillGap.map((skill) => (

                    <span
                      className="skill-badge missing"
                      key={skill}
                    >
                      {skill}
                    </span>

                  ))}

                </div>

              )}

            </div>

          </section>

        )}

      </main>

    </div>
  );
}

export default App;