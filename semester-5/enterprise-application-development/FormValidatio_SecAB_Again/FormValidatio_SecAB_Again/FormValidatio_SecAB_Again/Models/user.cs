using System.ComponentModel.DataAnnotations;
namespace FormValidatio_SecAB_Again.Models
{
    public class user
    {

        [Required(ErrorMessage ="Username is required")]
        [StringLength(20,MinimumLength =3, ErrorMessage ="Range should 3=10")]
        public string Uname { get; set; }


        [Required(ErrorMessage = "Passowrd is required")]
        [DataType(DataType.Password)]
        [StringLength(20, MinimumLength = 3, ErrorMessage = "Range should 3=10")]

        public string Upass { get; set; }
    }
}
