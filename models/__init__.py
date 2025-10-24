"""
Модуль с ORM-моделями приложения.

Экспортирует основные классы из `models/dao.py`.
"""

from .dao import (
	Base,
	UserRole,
	VacancyStatus,
	User,
	HRProfile,
	Resume,
	Vacancy,
	InterviewStage1,
	InterviewStage2,
	CandidateReport,
)

__all__ = [
	'Base',
	'UserRole',
	'VacancyStatus',
	'User',
	'HRProfile',
	'Resume',
	'Vacancy',
	'InterviewStage1',
	'InterviewStage2',
	'CandidateReport',
]