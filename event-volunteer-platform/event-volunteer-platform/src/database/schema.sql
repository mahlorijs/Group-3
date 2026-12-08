-- Local Event and Volunteer Management Platform schema (refine into your final ERD)
CREATE DATABASE IF NOT EXISTS volunteer_platform;
USE volunteer_platform;

CREATE TABLE User (
  UserID       INT AUTO_INCREMENT PRIMARY KEY,
  Name         VARCHAR(100) NOT NULL,
  Email        VARCHAR(150) NOT NULL UNIQUE,
  Phone        VARCHAR(20),
  PasswordHash VARCHAR(255) NOT NULL,
  Role         ENUM('volunteer','organiser','admin') NOT NULL DEFAULT 'volunteer',
  Area         VARCHAR(100),
  Interests    VARCHAR(255),
  Skills       VARCHAR(255),
  Availability VARCHAR(255),
  DateJoined   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Organisation (
  OrgID              INT AUTO_INCREMENT PRIMARY KEY,
  UserID             INT NOT NULL UNIQUE,
  OrgName            VARCHAR(150) NOT NULL,
  Description        TEXT,
  ContactPerson      VARCHAR(100),
  RegistrationNumber VARCHAR(50),
  LogoPath           VARCHAR(255),
  ApprovalStatus     ENUM('Pending','Approved','Rejected') NOT NULL DEFAULT 'Pending',
  FOREIGN KEY (UserID) REFERENCES User(UserID) ON DELETE CASCADE
);

CREATE TABLE Category (
  CategoryID   INT AUTO_INCREMENT PRIMARY KEY,
  CategoryName VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE Event (
  EventID          INT AUTO_INCREMENT PRIMARY KEY,
  OrgID            INT NOT NULL,
  Title            VARCHAR(150) NOT NULL,
  Description      TEXT,
  CategoryID       INT NOT NULL,
  Date             DATE NOT NULL,
  StartTime        TIME NOT NULL,
  EndTime          TIME NOT NULL,
  Address          VARCHAR(255) NOT NULL,
  VolunteersNeeded INT NOT NULL CHECK (VolunteersNeeded > 0),
  Status           ENUM('Open','Full','Completed','Cancelled') NOT NULL DEFAULT 'Open',
  FOREIGN KEY (OrgID)      REFERENCES Organisation(OrgID) ON DELETE CASCADE,
  FOREIGN KEY (CategoryID) REFERENCES Category(CategoryID)
);

CREATE TABLE Signup (
  SignupID     INT AUTO_INCREMENT PRIMARY KEY,
  EventID      INT NOT NULL,
  VolunteerID  INT NOT NULL,
  Status       ENUM('Confirmed','Waiting','Withdrawn') NOT NULL,
  DateSignedUp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (EventID)     REFERENCES Event(EventID) ON DELETE CASCADE,
  FOREIGN KEY (VolunteerID) REFERENCES User(UserID)   ON DELETE CASCADE,
  -- Prevents double sign-ups. NOTE: a volunteer who withdraws then re-joins would hit this;
  -- handle by updating the existing row's Status instead of inserting a new one.
  UNIQUE KEY uq_event_volunteer (EventID, VolunteerID)
);

CREATE TABLE Attendance (
  AttendanceID INT AUTO_INCREMENT PRIMARY KEY,
  SignupID     INT NOT NULL UNIQUE,
  Attended     ENUM('Attended','No-show') NOT NULL,
  HoursWorked  DECIMAL(4,2) NOT NULL DEFAULT 0,
  FOREIGN KEY (SignupID) REFERENCES Signup(SignupID) ON DELETE CASCADE
);

CREATE TABLE Announcement (
  AnnouncementID INT AUTO_INCREMENT PRIMARY KEY,
  EventID        INT NOT NULL,
  Message        VARCHAR(500) NOT NULL,
  Date           DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (EventID) REFERENCES Event(EventID) ON DELETE CASCADE
);

-- Supports Module G in-site notifications page
CREATE TABLE Notification (
  NotificationID INT AUTO_INCREMENT PRIMARY KEY,
  UserID         INT NOT NULL,
  Message        VARCHAR(255) NOT NULL,
  IsRead         BOOLEAN NOT NULL DEFAULT FALSE,
  DateCreated    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (UserID) REFERENCES User(UserID) ON DELETE CASCADE
);
