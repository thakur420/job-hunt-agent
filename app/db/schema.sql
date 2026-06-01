-- ==========================================
-- AI Job Hunt Agent Database Schema
-- ==========================================

-- Drop tables if they already exist
DROP TABLE IF EXISTS applications;
DROP TABLE IF EXISTS jobs;

-- ==========================================
-- Jobs Table
-- ==========================================
CREATE TABLE jobs (
    id SERIAL PRIMARY KEY,

    title VARCHAR(255) NOT NULL,
    company VARCHAR(255) NOT NULL,

    location VARCHAR(255),

    url TEXT,

    description TEXT,

    score INTEGER DEFAULT 0,

    status VARCHAR(50) DEFAULT 'new',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- Applications Table
-- ==========================================
CREATE TABLE applications (
    id SERIAL PRIMARY KEY,

    job_id INTEGER NOT NULL,

    applied BOOLEAN DEFAULT FALSE,

    interview_status VARCHAR(50),

    notes TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_job
        FOREIGN KEY (job_id)
        REFERENCES jobs(id)
        ON DELETE CASCADE
);

-- ==========================================
-- Helpful Indexes
-- ==========================================
CREATE INDEX idx_jobs_company
ON jobs(company);

CREATE INDEX idx_jobs_status
ON jobs(status);

CREATE INDEX idx_applications_job_id
ON applications(job_id);