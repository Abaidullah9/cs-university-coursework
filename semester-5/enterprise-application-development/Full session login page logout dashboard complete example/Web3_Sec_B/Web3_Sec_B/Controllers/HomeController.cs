using Microsoft.AspNetCore.Mvc;
using System.Diagnostics;
using Web3_Sec_B.Models;

namespace Web3_Sec_B.Controllers
{
    public class HomeController : Controller
    {

        public IActionResult login()
        {

            if(HttpContext.Session.GetString("uet") == null)
            {

                return View();
            }
            else
            {
                return RedirectToAction("dashboard");
            }
        }

        [HttpPost]
        public IActionResult check(string uname, string upass)
        {
            if (uname == "danish" && upass == "123")
            {
                HttpContext.Session.SetString("uet",uname);

                return RedirectToAction("dashboard");
            }
            else
            {
                return RedirectToAction("login");
            }
        }

        public IActionResult dashboard()
        {

            if(HttpContext.Session.GetString("uet")==null)
            {
                return RedirectToAction("login");
            }
            else
            {
                //ViewBag.danish = 50;

                //ViewData["uet"] = 30;

                List<student> mylist = new List<student>();
                mylist.Add(new student { Name = "danish", Age = "20" });

                mylist.Add(new student { Name = "Ali", Age = "20" });

                mylist.Add(new student { Name = "fatima", Age = "20" });

                mylist.Add(new student { Name = "zoha", Age = "20" });

                mylist.Add(new student { Name = "usman", Age = "20" });

                return View(mylist);
            }
            
        }

        public IActionResult logout()
        {
            HttpContext.Session.Clear();
            return RedirectToAction("login");
        }
        

       
    }
}
