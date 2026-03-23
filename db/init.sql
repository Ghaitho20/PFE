CREATE TABLE IF NOT EXISTS projects (
    id SERIAL PRIMARY KEY,
    repo_github VARCHAR(255) NOT NULL,
    branch VARCHAR(255),
    cloud_provider VARCHAR(50),
    env_file TEXT,
    region VARCHAR(100),
    cicd_platform VARCHAR(50)
);