using FormValidation_Sec_C.Models;
using Microsoft.AspNetCore.Mvc;
using System.Diagnostics;

namespace FormValidation_Sec_C.Controllers
{
    public class HomeController : Controller
    {

     
        [HttpGet]
        public IActionResult Login()
        {
            return View();
        }

        public IActionResult Dashboard()
        {
            return View();
        }

        [HttpPost]
        public IActionResult Login(user obj)
        {
            if (ModelState.IsValid) 
            {
                return RedirectToAction("dashboard");
            
            }
            else
            {

                return View(obj);
            }


        }

    }
}
