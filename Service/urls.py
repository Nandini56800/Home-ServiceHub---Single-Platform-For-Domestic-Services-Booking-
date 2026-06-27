from django.urls import path
from .views import *

urlpatterns = [
    path('adminhome/',adminhome),
    path('userhome/', userhome, name='userhome'),

    path('servicedetailsform/',servicedetailsform),
    path('servicedetailsview/',servicedetailsview),
    path('servicedetailsdelete/<int:srv_id>',servicedetailsdelete),
    path('servicedetailsedit/<int:srv_id>',servicedetailsedit),
    path('servicedetailsupdate/<int:srv_id>',servicedetailsupdate),

    path('userdetailsform/',userdetailsform),
    path('userdetailsview/',userdetailsview),
    path('userdetailsdelete/<int:usr_id>',userdetailsdelete),
    path('userdetailsedit/',userdetailsedit),
    path('userdetailsupdate/<int:usr_id>',userdetailsupdate),


    path('userservicerequestform/',userservicerequestform),
    path('userservicerequestview/',userservicerequestview),
    path('userservicerequestdelete/<int:usreq_id>',userservicerequestdelete),
    path('userservicerequestedit/<int:usreq_id>',userservicerequestedit),
    path('userservicerequestupdate/<int:usreq_id>',userservicerequestupdate),
    
    path('workerservicerequestview/',workerservicerequestview),


    path('assignworkersdetailsform/',assignworkersdetailsform),
    path('assignworkersdetailsview/',assignworkersdetailsview),
    path('assignworkersdetailsdelete/<int:awd_id>',assignworkersdetailsdelete),
    path('assignworkersdetailsedit/',assignworkersdetailsedit),
    path('assignworkersdetailsupdate/<int:awd_id>',assignworkersdetailsupdate),

    path('assignworktableform/',assignworktableform),
    path('assignworktableview/',assignworktableview),
    path('uassignworktableview/',uassignworktableview),
    path('assignworktabledelete/<int:awt_id>',assignworktabledelete),
    path('assignworktableedit/<int:awt_id>',assignworktableedit),
    path('assignworktableupdate/<int:awt_id>',assignworktableupdate),
    


    
    path('feedbackform/',feedbackform),
    path('feedbackview/',feedbackview),
    path('feedbackdelete/<int:fd_id>',feedbackdelete),
    path('feedbackedit/<int:fd_id>',feedbackedit),
    path('feedbackupdate/<int:fd_id>',feedbackupdate),
    path('acceptrequest/',accepted_request,name="accepted_request"),
    path('service/update_visit_status/<int:req_id>/', update_visit_status, name='update_visit_status'),
    path('updateworkcompletion/<int:id>/', update_work_completion, name='update_work_completion'),
    path('user_notifications/', user_notifications, name='user_notifications'),
    path('user/payment/<int:srid>/', razorpay_payment, name='razorpay_payment'),
    path('user/cashpaid/<int:srid>/', mark_cash_paid, name='mark_cash_paid'),
    
    path('payment/razorpay/<int:work_id>/', razorpay_payment, name='razorpay_payment'),

    path('payment/razorpay/callback/<int:work_id>/', razorpay_callback, name='razorpay_callback'),
    path('payment/success/',razorpay_success, name='razorpay_success'),
    path('cancel_request/<int:id>/', cancel_request, name='cancel_request'),








    
    
]
