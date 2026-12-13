using Microsoft.AspNetCore.Mvc;

namespace Web2_Sec_B.Controllers
{
    public class LoginController : Controller
    {

        public string display()
        {
            return "pakistan zindabad";
        }

        public int sum(int num1, int num2)
        {
            return num1 + num2;
        }

        public IActionResult loginpage()
        {
            return View();
        }


    }
}
