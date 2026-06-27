from django.contrib import messages
from django.shortcuts import render,redirect
from .models import *
from django.db.models import Q
from django.utils import timezone
import datetime

def adminhome(request):
    return render(request,"adminhome/home.html")
from django.db.models import Avg
from Service.models import assignworkersdetails, assignworktable, feedback

from django.db.models import Q, Avg
from django.shortcuts import render
from .models import assignworkersdetails, assignworktable, feedback

from django.db.models import Q, Avg

def userhome(request): 
    q = request.GET.get('q', '').strip()
    c = request.GET.get('c', '').strip()
    ch = request.GET.get('charges', '').strip()

    data = assignworkersdetails.objects.all()

    if q:
        data = data.filter(servicetype__icontains=q)
    if c:
        data = data.filter(location__icontains=c)
    if ch:
        try:
            min_charge, max_charge = map(int, ch.split('-'))
            data = data.filter(serviceid__servicecharges__gte=min_charge, serviceid__servicecharges__lte=max_charge)
        except:
            pass  # Skip filtering if format is incorrect

    for worker in data:
        works = assignworktable.objects.filter(workdoneby__iexact=worker.workersname.strip())
        avg = feedback.objects.filter(work__in=works).aggregate(avg=Avg('rating'))['avg']
        worker.avg_rating = round(avg, 1) if avg else 0

    context = {
        'data': data,
        'query': q,
        'location': c,
        'message': "No matching services found." if not data else ""
    }
    return render(request, "adminhome/userhome.html", context)




def servicedetailsform(request):
     if request.method=="POST":
          sname=request.POST.get("sname")
          stype=request.POST.get("stype")
          sdec=request.POST.get("sdescription")
          scrgs=request.POST.get("samount")

          s=servicedetails()

          s.servicename=sname
          s.servicetype=stype
          s.servicedescription=sdec
          s.servicecharges=scrgs
          s.save()
          return redirect("/service/servicedetailsview/")
     return render(request,"adminhome/servicedetailsform.html")


def servicedetailsview(request):
     serv=servicedetails.objects.all()
     return render(request,"adminhome/servicedetailsview.html",{"srrrr":serv})

def servicedetailsdelete(request,srv_id):
     serv=servicedetails.objects.get(id=srv_id)
     serv.delete()
     return redirect("/service/servicedetailsview/")

def servicedetailsedit(request,srv_id):
     serv=servicedetails.objects.get(id=srv_id)
     return render(request,"adminhome/servicedetailsedit.html",{'serv':serv})


def servicedetailsupdate(request,srv_id):
     if request.method=="POST":
          sname=request.POST.get("sname")
          stype=request.POST.get("stype")
          sdec=request.POST.get("sdescription")
          scrgs=request.POST.get("samount")

          s=servicedetails(id=srv_id)

          s.servicename=sname
          s.servicetype=stype
          s.servicedescription=sdec
          s.servicecharges=scrgs
          s.save()
          return redirect("/service/servicedetailsview/")
          


def userdetailsform(request):
    if request.method == "POST":
        fullname = request.POST.get('ufullname')
        gender = request.POST.get('utype')
        dob = request.POST.get('udate')
        address = request.POST.get('uaddress')
        email = request.POST.get('uemail')
        number = request.POST.get('unumber')
        password = request.POST.get('upassword')  # make sure your form collects this too

        userdetails.objects.create(
            userfullname=fullname,
            usergender=gender,
            userdob=dob,
            useraddress=address,
            useremail=email,
            usercontactnumber=number,
            password=password
        )
        messages.success(request, "✅ Successfully Registered!")
        
        # Redirect to user home
        return redirect('userhome')  # Make sure 'userhome' matches your URL name
        
    return render(request, 'userdetailsform.html')






def userdetailsview(request):
     userdet=userdetails.objects.all()
     return render(request,"adminhome/userdetailsview.html",{"usrdet":userdet})


def userdetailsdelete(request,usr_id):
     usrd=userdetails.objects.get(id=usr_id)
     usrd.delete()
     return redirect("/service/userdetailsview/")

def userdetailsedit(request):
     usr_id=request.session['u_id']
     usrd=userdetails.objects.get(id=usr_id)
     return render(request,"adminhome/userdetailsedit.html",{'usrd':usrd})

def userdetailsupdate(request,usr_id):
     if request.method=="POST":
          uname=request.POST.get("ufullname")
          ugender=request.POST.get("utype")
          udob=request.POST.get("udate")
          udaddress=request.POST.get("uaddress")
          udemail=request.POST.get("uemail")
          ucontactno=request.POST.get("unumber")

          u=userdetails(id=usr_id)

          u.userfullname=uname
          u.usergender=ugender
          u.userdob=udob
          u.useraddress=udaddress
          u.useremail=udemail
          u.usercontactnumber=ucontactno
          u.save()
          return redirect("/service/userdetailsview/")




from datetime import datetime


def userservicerequestform(request):
    if request.method == "POST":
        usrsid = request.POST.get("ussid")
        fusrsid = servicedetails.objects.get(id=usrsid)

        usruid = request.POST.get("usuid")
        fusruid = userdetails.objects.get(id=usruid)

        urd = request.POST.get("rdate")
        w_id = request.POST.get("w_id")
        wid = assignworkersdetails.objects.get(id=w_id)
        visit_date = request.POST.get("visit_date")
        visit_time = request.POST.get("visit_time")
        visit_status = request.POST.get("visit_status")
        visit_address = request.POST.get("visit_address")

        u = userservicerequest()
        u.serviceid = fusrsid
        u.userid = fusruid
        u.requestdate = urd
        u.requeststatus = 'New Request'
        u.wid = wid
        u.visit_address = visit_address

        # Assign new fields
        u.visit_date = visit_date
        u.visit_time = visit_time
        u.visit_status = 'pending'

        u.save()

        message = "Your Request is Sent For Service..!"

    return render(request, "adminhome/userhome.html", {'message': message})



def userservicerequestview(request):
     uid=request.session['u_id']
     usrserrequ=userservicerequest.objects.filter(userid=uid)

     return render(request,"adminhome/userservicerequestview.html",{"ussereq":usrserrequ})

def workerservicerequestview(request):
     uid=request.session['w_id']
     usrserrequ=userservicerequest.objects.filter(wid=uid)
     return render(request,"adminhome/workerservicerequestview.html",{"ussereq":usrserrequ})



def userservicerequestdelete(request,usreq_id):
     usrq=userservicerequest.objects.get(id=usreq_id)
     usrq.delete()
     return redirect("/service/userservicerequestview/")

def userservicerequestedit(request,usreq_id):
     
     wid=request.GET.get('wn')
     wn=assignworkersdetails.objects.filter(id=wid)
     usreq=servicedetails.objects.filter(id=usreq_id)
     #print(usreq_id)
     current_date = timezone.now().date()
     #current_day = current_date.day
     return render(request,"adminhome/userservicerequestedit.html",{'usreq':usreq,'cd':current_date,'wn':wn})

def userservicerequestupdate(request,usreq_id):
     
          #usrsid=request.POST.get("ussid")
          #fusrsid=servicedetails.objects.get(id=usrsid)
          #usruid=request.POST.get("usuid")
          #fusruid=userdetails.objects.get(id=usruid)
          #urd =request.POST.get("rdate")
          urs=request.GET.get("ac")

          u=userservicerequest.objects.get(id=usreq_id)

          #u.serviceid=fusrsid
          #u.userid=fusruid
          #u.requestdate=urd
          u.requeststatus=urs
          u.save()
          return redirect("/service/workerservicerequestview/")


def assignworkersdetailsform(request):
     if request.method=="POST":
          woname=request.POST.get("wname")
          wdob=request.POST.get("adate")
          wexperience=request.POST.get("aexp")
          wservicetype=request.POST.get("astype")
          wcontact=request.POST.get("anumber")

          a=assignworkersdetails()

          a.workersname =woname
          a.workersdob=wdob
          a.workersexperience= wexperience
          a.servicetype=wservicetype
          a.workerscontactnumber=wcontact
          a.save()
     return render(request,"adminhome/assignworkersdetailsform.html")


def assignworkersdetailsview(request):
    aswkdet=assignworkersdetails.objects.all()
    return render(request,"adminhome/assignworkersdetailsview.html",{"asswrkdet":aswkdet})


def assignworkersdetailsdelete(request,awd_id):
   aswd=assignworkersdetails.objects.get(id=awd_id)
   aswd.delete()
   return redirect("/service/assignworkersdetailsview/")


def  assignworkersdetailsedit(request):
     awd_id=request.session['w_id']
     aswd=assignworkersdetails.objects.get(id=awd_id)
     return render(request,"adminhome/assignworkersdetailsedit.html",{'aswd':aswd})

def  assignworkersdetailsupdate(request,awd_id):
     if request.method=="POST":
          woname=request.POST.get("wname")
          wdob=request.POST.get("adate")
          wexperience=request.POST.get("aexp")
          wservicetype=request.POST.get("astype")
          wcontact=request.POST.get("anumber")

          a=assignworkersdetails(id=awd_id)

          a.workersname =woname
          a.workersdob=wdob
          a.workersexperience= wexperience
          a.servicetype=wservicetype
          a.workerscontactnumber=wcontact
          a.save()
          return redirect("/service/assignworkersdetailsview/")



def assignworktableform(request):
     wid=request.session['w_id']
     if request.method=="POST":
          
          srid=request.POST.get("sid")
          frid=userservicerequest.objects.get(id=srid)
          ast=request.POST.get("astatus")
          wrkdes=request.POST.get("awdescp")
          totamt=request.POST.get("aamt")
          compdate=request.POST.get("acdate")

          a=assignworktable()

          a.servicerequestid=frid
          a.assignstatus=ast
          a.workdescription=wrkdes
          a.totalamount=totamt
          a.completeddate=compdate
          a.save()
     return render(request,"adminhome/assignworktableform.html",{'usrqst':userservicerequest.objects.filter(wid=wid,requeststatus='Accepted')})

# def assignworktableview(request):
#     aswkt=assignworktable.objects.all()
#     return render(request,"adminhome/assignworktableview.html",{"awt":aswkt})



def assignworktableview(request):
    # Get worker name from session
    worker_name = request.session.get('workername')

    if not worker_name:
        # Optionally redirect or raise error if session data is missing
        return render(request, "adminhome/error.html", {"message": "Worker session not found"})

    # Filter assignworktable by workdoneby (worker name from session)
    aswkt = assignworktable.objects.filter(workdoneby=worker_name)

    return render(request, "adminhome/assignworktableview.html", {"awt": aswkt})


def uassignworktableview(request):
    aswkt=assignworktable.objects.all()
    return render(request,"adminhome/uassignworktableview.html",{"awt":aswkt})

def assignworktabledelete(request,awt_id):
   aswt=assignworktable.objects.get(id=awt_id)
   aswt.delete()
   return redirect("/service/assignworktableview/")

def assignworktableedit(request,awt_id):
     aswt=assignworktable.objects.get(id=awt_id)
     return render(request,"adminhome/assignworktableedit.html",{'aswt':aswt})

def assignworktableupdate(request,awt_id):
     if request.method=="POST":
          srid=request.POST.get("sid")
          frid=userservicerequest.objects.get(id=srid)
          ast=request.POST.get("astatus")
          wrkdes=request.POST.get("awdescp")
          totamt=request.POST.get("aamt")
          compdate=request.POST.get("acdate")

          a=assignworktable(id=awt_id)

          a.servicerequestid=frid
          a.assignstatus=ast
          a.workdescription=wrkdes
          a.totalamount=totamt
          a.completeddate=compdate
          a.save()
          return redirect("/service/assignworktableview/")






from django.contrib import messages
from django.shortcuts import render, redirect

def feedbackform(request):
    try:
        usid = request.session.get("u_id")
        user = userdetails.objects.get(id=usid) if usid else None
    except userdetails.DoesNotExist:
        user = None
        messages.error(request, "User not found. Please log in again.")
        return redirect("login")

    assigned_work = None

    if user:
        try:
            # Get the user's service requests
            service_requests = userservicerequest.objects.filter(user=user)

            # Get the most recent assigned work related to this user
            assigned_work = assignworktable.objects.filter(servicerequestid__in=service_requests).last()
        except:
            assigned_work = None

    if request.method == "POST" and user and assigned_work:
        try:
            feddec = request.POST.get("fdescp")
            feddate = request.POST.get("fdate")
            rating = request.POST.get("rating")

            f = feedback()
            f.userid = user
            f.work = assigned_work
            f.feedbackdescription = feddec
            f.feedbackdate = feddate
            f.rating = int(rating) if rating else 5
            f.save()

            messages.success(request, "Feedback submitted successfully!")
            return redirect("feedbackform")
        except Exception as e:
            messages.error(request, f"An unexpected error occurred: {str(e)}")

    return render(request, "adminhome/feedbackform.html", {
        'user': user,
        'assigned_work': assigned_work,
    })




def feedbackview(request):
    fdbckt=feedback.objects.all()
    return render(request,"adminhome/feedbackview.html",{"feedbck":fdbckt})

def feedbackdelete(request,fd_id):
   feedbk=feedback.objects.get(id=fd_id)
   feedbk.delete()
   return redirect("/service/feedbackview/")


def feedbackedit(request,fd_id):
   feedbk=feedback.objects.get(id=fd_id)
   return render(request,"adminhome/feedbackedit.html",{'feedbk':feedbk,'user':userdetails.objects.all()})


def feedbackupdate(request,fd_id):
     if request.method=="POST":
          usid=request.POST.get("fid")
          fuid=userdetails.objects.get(id=usid)
          feddec=request.POST.get("fdescp")
          feddate=request.POST.get("fdate")

          f=feedback(id=fd_id)

          f.userid=fuid
          f.feedbackdescription=feddec
          f.feedbackdate=feddate
          f.save()
          return redirect("/service/feedbackview/")



def accepted_request(request):
     return render(request,"adminhome/accpted_requests.html",{'usrqst':userservicerequest.objects.filter(requeststatus='Accepted')})



from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404, redirect

@csrf_exempt
def update_visit_status(request, req_id):
    if request.method == 'POST':
        visit_status = request.POST.get('visit_status')
        service_req = get_object_or_404(userservicerequest, id=req_id)
        service_req.visit_status = visit_status
        service_req.save()
    return redirect('accepted_request')  # Replace with your URL name


from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404, redirect

@csrf_exempt
def update_visit_status(request, req_id):
    if request.method == 'POST':
        visit_status = request.POST.get('visit_status')
        service_req = get_object_or_404(userservicerequest, id=req_id)
        service_req.visit_status = visit_status
        service_req.save()
    return redirect('accepted_request')  # Replace with your URL name

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import userservicerequest, assignworktable

def update_work_completion(request, id):
    sr = get_object_or_404(userservicerequest, id=id)

    # ✅ Prevent multiple updates
    if assignworktable.objects.filter(servicerequestid=sr).exists():
        messages.warning(request, "Work has already been completed for this service request.")
        return redirect('accepted_request')

    if request.method == "POST":
        assignstatus = request.POST.get("assignstatus")
        workdescription = request.POST.get("workdescription")
        totalamount = request.POST.get("totalamount")
        completeddate = request.POST.get("completeddate")
        workdoneby = request.POST.get("workdoneby")
        remarks = request.POST.get("remarks")
        workphoto = request.FILES.get("workphoto")

        assignworktable.objects.create(
            servicerequestid=sr,
            assignstatus=assignstatus,
            workdescription=workdescription,
            totalamount=totalamount,
            completeddate=completeddate,
            workdoneby=workdoneby,
            remarks=remarks,
            workphoto=workphoto
        )

        messages.success(request, "Work completion updated successfully.")
        return redirect('accepted_request')

    return render(request, "adminhome/update_work_completion.html", {'sr': sr})

from Service.models import userservicerequest

from django.shortcuts import render
from Service.models import userservicerequest


def user_notifications(request):
    user_id = request.session.get("u_id")
    user_requests = userservicerequest.objects.filter(userid=user_id)

    return render(request, "adminhome/notifications.html", {
        "user_requests": user_requests
    })

from django.shortcuts import redirect
from django.views.decorators.csrf import csrf_exempt
from .models import assignworktable

@csrf_exempt
def pay_now(request, work_id):
    work = assignworktable.objects.get(id=work_id)
    # Dummy Payment Logic - you can integrate Razorpay here
    work.payment_status = "Paid"
    work.save()
    return redirect('user_notifications')  # adjust this to your URL name
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from .models import userservicerequest

def cancel_request(request, id):
    user_id = request.session.get('u_id')  # Get logged-in user's ID

    if not user_id:
        messages.error(request, "You must be logged in to cancel a request.")
        return redirect('user_login')  # Replace with actual login URL name

    # Get user's specific service request
    request_obj = get_object_or_404(userservicerequest, id=id, userid_id=user_id)

    # ✅ Allow cancellation only if status is "New Request" or "Accepted" and visit_status is "pending"
    if request_obj.requeststatus in ["New Request", "Accepted"] and request_obj.visit_status == "pending":
        request_obj.requeststatus = "Cancelled"
        request_obj.visit_status = "Cancelled"
        request_obj.save()
        messages.success(request, "Your service request has been cancelled.")
    else:
        messages.warning(request, "Request cannot be cancelled at this stage.")

    return redirect('/service/userservicerequestview')  # Redirect to user request view




from django.shortcuts import render, get_object_or_404, redirect
from .models import assignworktable
import razorpay
from django.conf import settings

def razorpay_payment(request, work_id):  # <-- make sure this matches `urls.py`
    work = get_object_or_404(assignworktable, id=work_id)

    if request.method == 'POST':
        payment_method = request.POST.get('method')
        
        if payment_method == 'cash':
            work.payment_status = 'Cash'
            work.save()
            return redirect('user_notifications')  # your notifications page
        elif payment_method == 'online':
            # Razorpay integration
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

            amount = int(work.totalamount) * 100  # in paise
            payment = client.order.create({
                "amount": amount,
                "currency": "INR",
                "payment_capture": 1
            })

            context = {
                "payment": payment,
                "work": work,
                "razorpay_key": settings.RAZORPAY_KEY_ID
            }
            return render(request, "adminhome/razorpay_payment.html", context)
    
    return redirect('user_notifications')

from django.views.decorators.csrf import csrf_exempt

from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect, get_object_or_404
from .models import assignworktable
import razorpay
from django.conf import settings


from django.contrib import messages

@csrf_exempt
def razorpay_success(request):
    if request.method == "POST":
        payment_id = request.POST.get("razorpay_payment_id")
        order_id = request.POST.get("razorpay_order_id")
        signature = request.POST.get("razorpay_signature")
        work_id = request.POST.get("work_id")

        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

        try:
            params_dict = {
                'razorpay_order_id': order_id,
                'razorpay_payment_id': payment_id,
                'razorpay_signature': signature
            }

            # Verify payment signature
            client.utility.verify_payment_signature(params_dict)

            work = get_object_or_404(assignworktable, id=work_id)
            work.payment_status = "Paid"
            work.save()

            messages.success(request, "Payment completed successfully!")

            return render(request, "adminhome/razorpay_success.html", {"work": work})

        except razorpay.errors.SignatureVerificationError:
            return render(request, "adminhome/payment_failed.html", {"error": "Signature verification failed."})

    return redirect("user_notifications")





@csrf_exempt
def razorpay_callback(request, work_id):
    if request.method == "POST":
        work = get_object_or_404(assignworktable, id=work_id)
        work.payment_status = "Online Paid"
        work.save()
        messages.success(request, "Payment completed successfully!")
        return redirect("user_notifications")


from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages




def mark_cash_paid(request, srid):
    sr = get_object_or_404(userservicerequest, id=srid)
    
    # Optional: mark payment status field in model if exists
    messages.success(request, f"Marked as cash paid for service {sr.serviceid}")
    return redirect('user_notifications')






