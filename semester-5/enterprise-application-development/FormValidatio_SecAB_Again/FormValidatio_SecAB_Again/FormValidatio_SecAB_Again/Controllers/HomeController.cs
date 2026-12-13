using FormValidatio_SecAB_Again.Models;
using Microsoft.AspNetCore.Mvc;
using System.Diagnostics;

namespace FormValidatio_SecAB_Again.Controllers
{
    public class HomeController : Controller
    {
        void sum(int num1)
        {
           
        }
        void sum(float num1)
        {

        }
        void sum(double num1)
        {

        }
        void sum(bool num1)
        {

        }

        public IActionResult dashboard()
        {

            return View();
        }

        [HttpGet]
        public IActionResult Login()
        {
            return View();
        }
        [HttpPost]
        public IActionResult Login(user tempobj)
        {

            if (ModelState.IsValid)
            {
                return RedirectToAction("dashboard");
            }
            else
            {

                return View();
            }


        }

        [HttpGet]

        public IActionResult getusers()
        {

            List<user> mylist = new List<user>();
            mylist.Add(new user { Uname="ali", Upass="123"});

            mylist.Add(new user { Uname = "zayan", Upass = "123" });

            mylist.Add(new user { Uname = "danish", Upass = "123" });

            mylist.Add(new user { Uname = "zafar", Upass = "123" });

            return Json(mylist);
        }

    }
}
