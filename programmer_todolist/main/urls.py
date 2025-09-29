from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/', views.signup, name='signup'),
    path('password-reset/', 
         auth_views.PasswordResetView.as_view(
             template_name='registration/password_reset_form.html',
             email_template_name='registration/password_reset_email.html',
             success_url='/password-reset/done/'
         ), 
         name='password_reset'),
    
    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(
             template_name='registration/password_reset_done.html'
         ), 
         name='password_reset_done'),
    
    path('password-reset-confirm/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(
             template_name='registration/password_reset_confirm.html',
             success_url='/password-reset-complete/'
         ), 
         name='password_reset_confirm'),
    
    path('password-reset-complete/', 
         auth_views.PasswordResetCompleteView.as_view(
             template_name='registration/password_reset_complete.html'
         ), 
         name='password_reset_complete'),
    
    # ... other existing URLs ...

    path('profile/edit/', views.profile_edit, name='profile_edit'),
    
    # Admin URLs
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('manage/programmers/', views.programmer_list, name='programmer_list'),
    path('manage/programmer/<int:programmer_id>/', views.programmer_detail, name='programmer_detail'),
    path('manage/projects/', views.project_list, name='project_list'),
    path('manage/statistics/', views.project_statistics, name='project_statistics'),
    
    # Project URLs
    path('create-project/', views.create_project, name='create_project'),
    path('assign-project/<int:project_id>/', views.assign_project, name='assign_project'),
    path('project/<int:project_id>/', views.project_detail, name='project_detail'),
    path('project/<int:project_id>/start/', views.start_project, name='start_project'),
    path('project/<int:project_id>/submit/', views.submit_project, name='submit_project'),
    path('approve-submission/<int:submission_id>/', views.approve_submission, name='approve_submission'),
]
