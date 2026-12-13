using System.ComponentModel.DataAnnotations;

namespace FormValidation_Sec_C.Models
{
    public class user
    {

        [Required(ErrorMessage ="Enter username please it is empty")]
        [StringLength(10,MinimumLength =3,ErrorMessage ="Range should be 3-10")]
        public string Uname { get; set; }

        [Required(ErrorMessage = "Enter password please it is empty")]

        public string UPass{ get; set; }
    }
}
