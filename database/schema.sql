

USE student_cbc_gradebook;

CREATE TABLE grade_levels (
    grade_id INT AUTO_INCREMENT PRIMARY KEY,
    grade_name VARCHAR(20) NOT NULL UNIQUE,
    education_level VARCHAR(50) NOT NULL
);

CREATE TABLE learners (
    learner_id INT AUTO_INCREMENT PRIMARY KEY,
    admission_number VARCHAR(30) NOT NULL UNIQUE,
    first_name VARCHAR(60) NOT NULL,
    last_name VARCHAR(60) NOT NULL,
    gender VARCHAR(20),
    date_of_birth DATE,
    grade_id INT NOT NULL,
    stream VARCHAR(30),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (grade_id)
        REFERENCES grade_levels(grade_id)

);

CREATE TABLe learning_areas (
    learning_area_id INT AUTO_INCREMENT PRIMARY KEY,
    area_code VARCHAR(30) NOT NULL UNIQUE,
    area_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE strands (
    strand_id INT AUTO_INCREMENT PRIMARY KEY,
    learning_area_id INT NOT NULL,
    strand_name VARCHAR(150) NOT NULL,

    FOREIGN KEY (learning_area_id)
        REFERENCES learning_areas(learning_area_id),

    UNIQUE (learning_area_id, strand_name)
);

CREATE TABLE sub_strands (
    sub_strand_id INT AUTO_INCREMENT PRIMARY KEY,
    strand_id INT NOT NULL,
    sub_strand_name VARCHAR(150) NOT NULL,

    FOREIGN KEY (strand_id)
        REFERENCES strands(strand_id),
    
    UNIQUE (strand_id, sub_strand_name)
);

CREATE TABLE competencies (
    competency_id INT AUTO_INCREMENT PRIMARY KEY,
    sub_strand_id INT NOT NULL,
    competency_description TEXT NOT NULL,

    FOREIGN KEY (sub_strand_id)
       REFERENCES sub_strands(sub_strand_id)
);

CREATE TABLE assessments (
    assessment_id INT AUTO_INCREMENT PRIMARY KEY,
    grade_id INT NOT NULl,
    learning_area_id INT NOT NULL,
    assessment_name VARCHAR(150) NOT NULL,
    assessment_type VARCHAR(50) NOT NULL,
    assessment_date DATE NOT NULL,
    term VARCHAR(30) NOT NULL,
    academic_year SMALLINT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (grade_id)
        REFERENCES grade_levels(grade_id),

    FOREIGN KEY (learning_area_id)
        REFERENCES learning_areas(learning_area_id)
);

CREATE TABLE learner_performance (
    performance_id INT AUTO_INCREMENT PRIMARY KEY,
    learner_id INT NOT NULL,
    assessment_id INT NOT NULL,
    competency_id INT NOT NULL,
    performance_level ENUM('EE', 'ME', 'AE', 'BE') NOT NULL,
    evidence_description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (learner_id)
       REFERENCES learners(learner_id),

    FOREIGN KEY (assessment_id)
       REFERENCES assessments(assessment_id),

    FOREIGN KEY (competency_id)
       REFERENCES competencies(competency_id),

    UNIQUE (learner_id, assessment_id, competency_id)
);

CREATE TABLE teacher_feedback (
    feedback_id INT AUTO_INCREMENT PRIMARY KEY,
    learner_id INT NOT NULL,
    learning_area_id INT NOT NULL,
    feedback_date DATE NOT NULL,
    strengths TEXT,
    areas_for_improvement TEXT,
    next_steps TEXT,

    FOREIGN KEY (learner_id)
        REFERENCES learners(learner_id),

    FOREIGN KEY (learning_area_id)
        REFERENCES learning_areas(learning_area_id)
);