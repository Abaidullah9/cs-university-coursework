using FormValidation_Sec_C_Again.Models;
using Microsoft.AspNetCore.Mvc;
using System.Diagnostics;

namespace FormValidation_Sec_C_Again.Controllers
{
    public class HomeController : Controller
    {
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
        public IActionResult Login(user temp)
        {
            if(ModelState.IsValid)
            {
                return RedirectToAction("dashboard");

            }
            else
            {

                return View(temp);

            }

        }

    }
}
